# Reviewing AI on non-emergency lines at a 911 center

**Chris Izworski** · [Michigan 911 work](https://izworskic.github.io/911/) · [Speaking](https://chrisizworski.com/chris-izworski-speaking/) · [AI in dispatch](https://chrisizworski.com/chris-izworski-ai-911/)

A vendor says its system handled six calls in ten. Ask what happened to the people who hung up.

This kit gives a 911 board or dispatch supervisor two checks to run before accepting that figure. The first counts outcomes in a sample. The second checks the public Michigan call totals a center might use to describe its workload. They answer different questions.

## 1. How many callers completed a task without a handoff?

Start with every call offered to the system during a defined period. Agree on a completion test for the task before looking at the results. For a request for office hours, for example, check whether the system gave the current hours for the correct office. A silent line tells you very little.

In this **fictional** 100-call sample, choose the first matching outcome for each call.

| Outcome | How to count it | Sample |
| --- | --- | ---: |
| Transferred | A person took over, even if that person completed the request. | 40 |
| Completed | The review confirmed the requested task was completed without a person taking over. | 40 |
| Disconnected | The call ended early without a confirmed completion or handoff. | 12 |
| Unknown | Evidence was missing or too ambiguous to classify the call. | 8 |

**Sixty calls had no confirmed handoff. Only forty have a confirmed completion.** The twenty-call difference matters when a board is trying to understand what callers experienced. An appropriate handoff can be the best outcome. These percentages alone cannot establish service quality, hours saved or staffing needs.

Run locally with Python 3.9 or later. Use aggregate counts only. Keep audio, identifiers and caller details out of this repository.

```sh
python3 review.py outcomes --total 100 --completed 40 --transferred 40 --disconnected 12 --unknown 8
```

If the counts do not add up, the program stops. With zero observations it leaves the percentages unavailable. Run a second review on the uncertain cases, preserving the original counts so the board can see what changed.

### Does a finished call mean finished work?

In [WNEM’s August 2024 report](https://www.wnem.com/2024/08/23/ai-answer-non-emergency-calls-saginaw-co/), a caller in a demonstration reports a fallen sign. A year later, [Chris Izworski explained the next step on WCMU](https://www.wcmu.org/local-regional-news/2025-10-15/ai-chatbots-now-taking-non-emergency-calls-in-grand-traverse-county). He described dispatchers reviewing reports after the call.

Try the same fictional report twice. Agree that the task is to deliver the location and problem to the right queue. Keep the caller’s experience identical in both trials.

| What the reviewer can verify | Call outcome | What still needs checking |
| --- | --- | --- |
| The correct queue received the location and problem without a live transfer. | Completed | Did someone review the report and decide what action to take? |
| The caller heard a confirmation, but the reviewer cannot verify receipt. | Unknown | Can the receiving system account for that report? |

A dispatcher reviewing a report later is different from taking over a live call. Count each call once. Track the follow-up separately. Neither interview establishes whether anyone repaired a sign.

## 2. What does the published total count?

[Compare Bay and Saginaw counties](https://izworskic.github.io/911/michigan-calls/) or [download all 141 reporting rows](https://izworskic.github.io/911/michigan-calls/michigan-911-2025.csv). Save the CSV beside the script. The source is the Michigan State 911 Committee’s [2026 annual report, Appendix A](https://www.michigan.gov/msp/-/media/Project/Websites/msp/911/About-SNC-Page/Annual-Reports/2026-Annual-Report-to-the-Michigan-Legislature.pdf#page=21), covering 2025.

```sh
python3 review.py michigan michigan-911-2025.csv
python3 -m unittest -v
```

The program checks row order by ID, six sums and the number of nonnumeric markers. Check the source cells themselves for transcription errors that leave the totals unchanged. The CSV carries 37 markers for missing or shared counts. The three regional summaries below the statewide total would double count traffic if added again.

| 2025 category | Published figures |
| --- | ---: |
| 911 voice, adding wireline, wireless and VoIP | 5,692,307 |
| Administrative | 6,653,312 |
| Texts to 911 | 47,176 |
| Texts from 911 | 124,750 |

The administrative column tells you which line rang. It cannot identify calls suitable for automation. Michigan’s table has no individual call outcomes, so the first exercise uses a separate example.

## Ask for a live demonstration

Have a caller change the subject just before a transfer. Stop the demonstration the instant a dispatcher answers. Record which words the dispatcher can see and hear, whether a request to speak with someone went through and how long the transfer took. [Try the fictional transfer](https://izworskic.github.io/911/#dispatcher-handoff).

## Published work and discussion

Chris Izworski directed Bay County and Saginaw County dispatch centers in Michigan and works at [Prepared](https://chrisizworski.com/chris-izworski-prepared/). This is an independent exercise. The sample represents no agency or vendor.

- [APCO International webinar 78131](https://www.apcointl.org/courses/lessons-learned-from-the-first-eccs-to-automate-non-emergency-calls-webinar-78131/) brings together Saginaw County and MACC 911 to discuss their first year of automated calls.
- [The Unstoppable Wave of Artificial Intelligence](https://www.thecall-digital.com/nenq/0125_issue_51/MobilePagedArticle.action?articleId=2054315), in NENA’s *The Call*, Issue 51, pages 8–11, covers procedures and backup plans.
- [What 911 Centers Need to Know Before Adopting AI](https://medium.com/@izworski/what-911-centers-need-to-know-before-adopting-ai-218dfbf769eb) covers how to choose a task and evaluate a rollout.
