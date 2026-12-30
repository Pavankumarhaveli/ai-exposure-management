# How the Friday calculation works

[Interactive exercise](../workshop.zip) · [Inputs](friday.json) · [Six comparisons](results.csv) · [Timing grid](sensitivity.csv)

## Boundary of the example

All three service changes are fictional and already have a candidate fix. All durations, priorities, capacities and outcomes are assumptions. The calculation never calls a model or loads a scanner result. The separate [reading exercise](../reading/README.md) scores actual responses to fictional text. It supplies no timing inputs. The time values are chosen to reveal when the decision changes, with no empirical probability assigned.

## One service changes its preparation route

The work starts Friday at 13:00 UTC. The three teams have separate reviewers. Each team can prepare its package independently. Within the card team, preparation, review, correction and owner approval are sequential. The example holds the priority policy fixed. Equipment, staffing, scope, evidence quality and cost could change alongside the route in practice.

| Route for A | Assemble | Check | Correct | Approve | Total | Ready UTC |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Existing rules | 72 | 35 | 0 | 25 | 132 | 15:12 |
| AI summary | 54 | 43 | 0 | 25 | 122 | 15:02 |
| AI extraction | 40 | 43 | 0 | 25 | 108 | 14:48 |
| Extraction with corrections | 40 | 43 | 13 | 25 | 121 | 15:01 |
| Structured supplier feed | 48 | 35 | 0 | 25 | 108 | 14:48 |

The sixth route keeps the extraction time and changes the result of Friday’s independent check. The other two teams take 88 and 96 minutes throughout. The input rows in `scenarios` contain label, minutes saved, extra checking, correction time and whether a Friday check for A passes.

## Why twelve minutes matter

The board selects at the cutoff, in order A, B, C. A routine change needs one slot and a complete, approved package by the deadline, inclusive. There is no first-come advantage. At the default cutoff, A must save at least 12 minutes after new review and correction costs. A summary saves ten. Extraction saves 24. Thirteen minutes of extra work reduces that to eleven.

The grid varies gross saving from 0 to 60 and extra review from 0 to 30 inclusive. With no rework there are 61 × 31 = 1,891 timing pairs. For each checking cost from 0 to 30, between 49 and 19 gross savings qualify. The sum of that arithmetic sequence is 1,054. This is a cross-check on the code, not an estimate of the likelihood of success.

## How outcomes are counted

- **Ready** is elapsed time before submission. **Selected** means the board booked the change. **Verified** requires independent Friday evidence. An inconclusive check uses the slot and remains open. The window cannot be backfilled at that point.
- **A, B and C** in the results file are the hours each change stayed open until verification. The Friday check is at 18:00, five hours after start. The next check is Monday 18:00, 77 hours after start. The workshop can move Monday verification to 19:00 for all deferred work.
- **Total** adds three elapsed durations. Two completed Friday changes yield 5 + 5 + 77 = 87. One yields 5 + 77 + 77 = 159. Three yield 15. Time to proof may differ from time to actual technical correction.
- **On time** counts verification against each service’s target. A and B are due Friday at 18:00, C on Monday at 18:00. Delaying Monday by one hour causes C to miss its target in the assisted route. Both routes now meet two deadlines and record 88 hours open. Rules leave A 73 hours late. Extraction leaves C one hour late.
- **Urgent on time** (`urgent_on_time`) counts only A and B. The columns `late_A`, `late_B` and `late_C` report elapsed hours beyond each target, floored at zero. The workshop compares the booked and verified sets separately. Identical checks can hide a slot consumed by a failed change.

The model assumes every outstanding item can be verified on Monday. A production backlog may persist longer. The unweighted total cannot measure business impact, exploitability, incident probability or loss. Cases needing emergency action fall outside the routine board.

## How to challenge the headline

1. Set corrections to 12, then 13 minutes. The package moves from exactly on time to one minute late.
2. Choose three slots. Without a submission for A, the third slot remains unused. With extraction, all three services can finish Friday.
3. Choose one slot. Funding speed for A pushes B, another urgent service, into Monday.
4. Move the cutoff to 15:12. Rules alone qualify. A supplier feed also matches extraction at the original deadline.
5. Check “Friday card check inconclusive”. Read the difference between booked and verified, then compare hours open.

## Could the change fit even with instant drafting?

The workshop includes a separate feasibility check. Enter the last evidence arrival and reviewer availability in minutes after Friday 13:00 UTC. If drafting took zero minutes, the earliest submission would be the later of these two inputs plus 35 minutes of review and 25 minutes of approval. Evidence arriving 61 minutes after the start puts submission at 15:01. The original cutoff is 15:00.

Deployment, rollback margin and independent verification must also fit in the minutes from the cutoff to 18:00. Moving the cutoff to 15:12 leaves 168 minutes. A 180-minute safe change would still need another plan. The check leaves the three modelled schedules unchanged. The board must verify available capacity, ranking and authority separately.

## Reproduce from the repository root

The model and unit tests require only Python 3.12 and its standard library.

```sh
python case/model.py
python -m unittest discover -s case -v
```

The first command regenerates the two CSVs from the case file. The workshop is self-contained and uses an independent JavaScript calculation. The [browser checks](browser_check.py) compare the three rows with the Python model on desktop and a narrow viewport. The [publication workflow](../.github/workflows/publication.yml) checks both implementations, creates the download archive, then typesets the document and verifies its figures and citations.
