import csv
import tempfile
import unittest
from pathlib import Path
from review import HEADERS, STATE, outcomes, check


class Review(unittest.TestCase):
    def test_last_step(self):
        text = outcomes(100, 40, 40, 12, 8)
        self.assertIn('60.0%', text)
        self.assertIn('40.0%', text)
        self.assertIn('20 calls', text)

    def test_empty_or_invalid(self):
        self.assertIn('unavailable', outcomes(0, 0, 0, 0, 0))
        for args in [(1,1,1,0,0), (10,1,2,3,0), (10,-1,11,0,0), (1,0.5,0.5,0,0)]:
            with self.assertRaises(ValueError):
                outcomes(*args)

    def test_only_known_completion_counts(self):
        self.assertIn('100.0%',outcomes(1,1,0,0,0))
        self.assertIn('0.0%',outcomes(1,0,0,0,1))

    def test_reconciliation_checks_totals_markers_and_ids(self):
        # Synthetic rows test the arithmetic, never published as evidence.
        rows = [[f'{i:03d}',21,'Example','Test row',*(['0']*6),'reported'] for i in range(1,142)]
        rows[0][4:10] = STATE
        for row in rows[1:38]:
            row[9] = '---'
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'sample.csv'
            def evaluate():
                with path.open('w',newline='') as f:
                    csv.writer(f).writerows([HEADERS]+rows)
                return check(path)
            self.assertIn('5,692,307', evaluate())
            for i,j,value in [(7,9,'0'),(2,5,'1'),(4,4,'n/a'),(5,0,'007')]:
                old=rows[i][j]
                rows[i][j]=value
                with self.assertRaises(ValueError):
                    evaluate()
                rows[i][j]=old


if __name__ == '__main__':
    unittest.main()
