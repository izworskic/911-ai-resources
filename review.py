"""Local checks for an administrative call review. Uses aggregate counts only."""
import argparse
import csv
from pathlib import Path

HEADERS = ['row', 'page', 'area', 'answering_point', 'wireline', 'wireless',
           'voip', 'text_to_911', 'text_from_911', 'administrative', 'coverage']
STATE = (303580, 4921799, 466928, 47176, 124750, 6653312)


def outcomes(total, completed, transferred, disconnected, unknown):
    values = (total, completed, transferred, disconnected, unknown)
    if any(type(n) is not int or n < 0 for n in values):
        raise ValueError('Use non-negative whole counts.')
    if sum(values[1:]) != total:
        raise ValueError('Assign every call to exactly one outcome. Check the total.')
    if total == 0:
        return 'No calls in the sample. Percentages unavailable.'
    other = total - transferred
    return '\n'.join([
        f'No confirmed handoff      {other:>6} / {total}   {other/total:.1%}',
        f'Confirmed self-service    {completed:>6} / {total}   {completed/total:.1%}',
        f'Disconnected              {disconnected:>6} / {total}',
        f'Outcome unknown           {unknown:>6} / {total}',
        f'Gap                       {other-completed:>6} calls',
    ])


def check(path):
    """Reconcile the published Michigan comparison export to Appendix A."""
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.reader(f))
    if not rows or rows[0] != HEADERS or len(rows) != 142:
        raise ValueError('Expected the Michigan 2025 CSV header and 141 detail rows.')
    sums = [0] * 6
    skipped = 0
    for i, row in enumerate(rows[1:], 1):
        if len(row) != 11 or row[0] != f'{i:03d}':
            raise ValueError(f'Check the order or column count at row {i}.')
        for j, cell in enumerate(row[4:10]):
            if cell.isascii() and cell.isdecimal():
                sums[j] += int(cell)
            elif cell in ('-', '---', '*', '**', '***'):
                skipped += 1
            else:
                raise ValueError(f'Unexpected count at row {i}, {HEADERS[j+4]}.')
    if tuple(sums) != STATE or skipped != 37:
        raise ValueError(f'Check the six column totals and markers. Found {sums}, {skipped} markers.')
    return (f'{len(rows)-1} rows, {skipped} nonnumeric markers. All six sums match page 24.\n'
            f'911 voice calls  {sum(sums[:3]):,}\nAdministrative  {sums[5]:,}\n'
            f'Texts to 911     {sums[3]:,}\nTexts from 911   {sums[4]:,}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    counts = sub.add_parser('outcomes', help='Review a sample of calls offered to automation.')
    for key in ('total', 'completed', 'transferred', 'disconnected', 'unknown'):
        counts.add_argument('--' + key, type=int, required=True)
    sub.add_parser('michigan', help='Reconcile the 2025 Michigan CSV.').add_argument('file')
    args = parser.parse_args()
    try:
        if args.command == 'michigan':
            print(check(args.file))
        else:
            print(outcomes(args.total, args.completed, args.transferred, args.disconnected, args.unknown))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
