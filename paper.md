# The last change window

**When does AI get a security fix verified sooner?**

A banking field guide to vulnerability and exposure management · @Pavankumarhaveli

## Who gets Friday?

At 15:00 on Friday, a fictional bank has two slots for three changes. Assume an AI assistant cuts preparation for card payments by 32 minutes and adds eight minutes of checking. The submission is ready 24 minutes earlier. What changes for the bank?

![The card fix is verified 72 hours earlier while statement export waits 72 hours longer. Both routes verify two changes on Friday.](preview/trade.png)

### The decision in this case

Reserve Friday for card payments and account access, the two urgent fixes. Before approving the swap, the change lead must confirm Monday’s verification slot and a fallback with the statement owner. If either is missing, escalate the conflict before the board decides.

The example shifts when a fix is verified. It cannot establish a delay to customer statements. A structured supplier feed ties the assisted route, so test that option before buying AI. All schedule timings are illustrative.

### The question to put to an AI vendor

> “Show me the last case your system got verified sooner. Which part of the work changed, what did the reviewer have to correct, and what happened to the next case in the queue?”

Read the research on pages 3–5. Try the bank case and supplier reading test on pages 6–12. Pages 13–16 cover cloud exceptions, a feasibility check and the pilot decision.

## From a finding to a release

AI can help a maintainer find and fix real defects. The harder question for a bank is how far the evidence follows that fix. A six-project pilot from GitHub and Microsoft gives us a useful place to start [1].

![The pilot reported 9,791 possible issues, 99 private reports, 55 fixes and 14 fixes in a release. Local deployment was unmeasured.](preview/funnel.png)

Seven researchers spent about two days per project checking findings after automated triage. The reduction to 99 private reports reflects selection and review. It cannot tell us the false-positive rate. The 14 released fixes were a snapshot on 15 November 2026. More could ship later.

### What maintainers can demonstrate

Mozilla reported that Firefox 150 shipped fixes for 271 vulnerabilities identified in an AI evaluation [2]. Anthropic’s opt-in programme recorded 85,077 reports by 15 December 2026, of which 21,337 could be matched to public fixes [3]. Several reports can concern the same release.

These are different projects, units and observation periods. Dividing one programme’s fixes by another’s reports would produce a meaningless comparison.

> A bank needs one more link. Identify the affected service, establish which release it actually runs and verify that the original condition has gone away. A release note can start that investigation.

## A faster queue can still grow

A resolution-time chart measures work that finished. It can improve while difficult cases accumulate. Ask for the oldest unresolved items before interpreting a productivity result.

![HackerOne reported that mean resolution time fell from 135 to 62 days while the unresolved valid backlog rose 131 percent.](preview/stock.png)

HackerOne reports both trends between 2024 and 2026 [5]. With a stable reporting scope, the backlog grows when more valid reports enter than leave. Closing more quick cases can separately pull down the average for completed work. The figures alone cannot identify the cause or isolate an AI effect.

### What enters the queue matters

The Jupyter Security Council recorded 181 reports by 16 October 2026. Of those, 88 were invalid or duplicates and 32 had been fixed and published [4]. A duplicate can describe a real issue. Keep those two reasons separate when measuring triage quality.

NIST reports a 263% increase in CVE submissions from 2020 to 2025 and describes prioritising which entries receive additional analysis [6]. Missing enrichment leaves a question open. It gives no reason to lower a service priority automatically.

### What changes when the response clock shrinks

Financial-sector guidance anticipates less time to act on exposed services [16, 17]. Rehearse a surge in credible reports while a supplier fix is pending. Assign an owner to the interim control and a deadline to check it. Keep new exposures, verified fixes and aged unresolved cases visible together. Sample rejected reports for urgent misses.

## Where AI earns a place

An assistant can help people read and compare evidence. The studies below measure different steps. The distance between a useful draft and a verified change matters when deciding what to buy.

| Reported result | Decision for the team |
| --- | --- |
| Code review [7] | For pull-request alerts, GitHub reported a median 28 minutes to an automatic commit and 90 to manual resolution. Neither establishes a verified deployment. |
| Duplicate work [8] | On one internal project, Microsoft reports about 45% fewer duplicates across repeat scans of the same code using deterministic methods. Test these first. |
| Prioritisation [9] | In 384 cases, the best F1 scores, combining precision and recall, were 0.79 for exploitation and 0.43 for a synthetic measure of mission impact. Check real impact with the owner. |
| Queue reduction [10] | A hybrid research system selected 82 high-priority entries from 3,983 findings. Review a sample of what disappeared from view. |

### What the reviewer contributes

In an incident-summary study, editors reported correcting factual errors at least “somewhat” on 33 of 75 drafts [11]. Another observational study associated AI adoption with 30% lower mean incident resolution time in month three, among incidents resolved within 12 hours [12]. Both concern incident operations. Neither measures bank patching.

> Use exact matching for structured facts. Try AI where a person must reconcile incompatible wording. Measure the checking and correction work as carefully as the time saved on the draft.

## The bank’s Friday decision

Three teams start at 13:00 UTC. Each needs one slot. At 15:00 the board ranks complete submissions A, B, C. The model assumes the owners authorise the ranked plan. Teams must confirm that decision in practice. Emergency changes use a separate route.

![Card payments is ready at 15:12 using rules. Account access is ready at 14:28 and statement export at 14:36.](preview/clock.png)

### What each change protects

A covers card payments across domestic and cross-border routes. B covers customer access to accounts. Both owners have committed to a verified fix by Friday at 18:00. C covers scheduled statement exports, with a target of Monday at 18:00. These are fictional commitments, independent of any regulatory deadline.

### What the exercise holds constant

Each team has its own reviewer and a tested change ready to submit once the evidence and approval steps finish. The two Friday slots include deployment and an independent check by 18:00. Any remaining work is assumed to pass verification on Monday at 18:00.

With rules alone, B and C make Friday. A waits from Friday 13:00 until Monday 18:00, a total of 77 hours. The other two wait five hours each. That gives 87 hours open across the three changes.

> These are elapsed hours until verification. The measure gives every change equal weight. It cannot tell us the likelihood or financial impact of an incident.

## What would the assistant actually do?

Card payments has a complete technical fix. The analyst must establish whether its evidence covers both payment routes. The following three lines are fictional extracts from different records.

### The source material

| Record | Extract |
| --- | --- |
| Inventory I7 | “Service CP uses the domestic authoriser and the separate international authoriser, profile P3.” |
| Supplier note S4 | “Release 8.4 includes the correction for domestic authorisations. For international traffic, see the regional supplement.” |
| Supplement S5 | “The overseas profile P3 is included in the corrected 8.4 bundle. Other overseas profiles remain under review.” |

### A useful draft for the reviewer

> “I7 lists two routes. S4 covers the domestic route. S5 names P3, but uses ‘overseas’ where I7 says ‘international’. Confirm the terms refer to the same deployed profile and check the signed bundle identifier before approval.”

This sample illustrates the desired response. Page 8 tests a narrower reading task with separate records. The assistant proposes a link and names the uncertainty. The reviewer checks an authoritative profile mapping, supplier provenance and build identity. If the mapping is absent, the case remains open.

### Where rules win

A stable supplier field linking profile ID, bundle and scope makes this comparison deterministic. Maintain that feed if it is dependable and less costly. Use language assistance for residual wording differences, with a source location for every proposed fact.

## Can AI read the supplier evidence?

Before assigning any time saving, test the reading task. We wrote 12 fictional two-line records about whether a correction covers profile P3 in release 8.4. We committed the prompt, expected answers and a literal rules comparator before collecting two AI responses.

![Eight exact matches for literal rules. Both AI passes matched all twelve records. The comparator held four additional cases for review.](preview/reading.png)

### What changed in the four cases?

The comparator recognised explicit statements and held unfamiliar wording. The AI responses resolved a group exception, a group exclusion and a confirmed alias. They also flagged a conflict where the rule requested review. On a proposed alias, both routes correctly held the case. No route proposed coverage contrary to the key.

### How to interpret the result

Two fresh GPT-6 sessions read the same records in opposite order. Neither received the key. A match required the decision and supporting line IDs. These are 12 cases read twice. The same model family helped write the examples and the answer key. No independent human labelled them.

> This is a demonstration of reading across two lines. The cautious rule kept the uncertain cases open. A better mapping table could close the gap. We measured neither reviewer effort nor production safety. The results do not supply the timings on the next page.

## Twelve minutes decide the weekend

The rules route needs 72 minutes to assemble the evidence, 35 to check it and 25 for approval. Total elapsed time is 132 minutes. With 120 minutes available, a net saving of 12 minutes gets the submission to the board exactly on time.

![Rules takes 132 minutes, a summary 122, extraction 108, extraction with corrections 121, and a structured feed 108. The cutoff is 120 minutes.](preview/paths.png)

### A faster draft that changes nothing

The summary saves 18 minutes of preparation and adds eight minutes of checking. Net saving is ten minutes. At 15:02 the submission is still late. The analyst may have freed time for other work, but this fix stays on Monday.

### Where the window moves

Extraction saves 32 minutes of preparation. After the same eight extra minutes of review, A is ready at 14:48. A structured feed that saves 24 minutes without extra review ties it. If the assistant’s draft requires 13 more minutes of correction, the submission arrives at 15:01.

> The most useful comparison is the time left after checking the work. None of these durations was measured with a live model. A bank should replace each assumption with a timestamp from its own process.

## Who waits when cards go first?

In both main routes, engineers complete two changes on Friday. A ticket count would show a tie. A service owner sees two different weekends.

![A moves from Monday to Friday. B stays on Friday. C moves from Friday to Monday. Both schedules have 87 total hours open.](preview/swap.png)

The card team gains 72 hours. The statement team gives up exactly 72. Under the stated commitments the assisted route meets three targets instead of two. A and B finish by Friday and C meets Monday’s target exactly.

### Challenge the recommendation

Move Monday verification to 19:00. Each route now records 88 hours open and meets two targets. With rules, card verification is 73 hours late. With extraction, statement verification is one hour late. The assisted route still protects both urgent commitments. Whether that is acceptable depends on the cost of delaying statements.

### What a responsible handover includes

Before assigning C to Monday, the board needs a named owner, a confirmed verification slot, the consequence of a late export and an escalation path. If statements have a binding earlier deadline, revisit the ordering or add capacity. Keep the original commitment visible until its owner authorises any change.

## How fragile is the result?

A vendor might give you an average time saving. Ask how much survives review, and how often that is enough to put a complete case in front of the board.

![The grid tests every whole-minute preparation saving from 0 to 60 and review increase from 0 to 30. The boundary is a net saving of 12 minutes.](preview/grid.png)

### What the grid can establish

The replay holds the board at 15:00, assumes no additional corrections and checks every pair of the stated whole-minute inputs. A reaches the board in 1,054 of 1,891 combinations. The grid is a set of constructed cases, with no likelihood assigned to any cell. Its fraction of successes is not a forecast.

### Three ways to overturn the result

At 15:12 rules qualify, but only 168 minutes remain for deployment, rollback margin and verification. Check feasibility first. Add a third slot and extraction can bring A forward without displacing C, reducing total hours open from 87 to 15. With just one slot, A pushes B, another urgent service, to Monday. Changing capacity changes the decision.

> Compare the price of a better supplier feed, a later cutoff and extra verification capacity with the full cost of the assistant. The right investment depends on which constraint actually binds.

## When a deployment lacks proof

Suppose the board selects A and B. The card change deploys, but the independent check covers only the domestic authoriser. The cross-border result is missing. What should the bank report on Friday evening?

![Rules verifies B and C with 87 hours open. Successful extraction verifies A and B with 87 hours. A missing check leaves B alone and 159 hours.](preview/check.png)

### The Friday report

> “Account access passed. Card payments deployed, with the cross-border check outstanding. The statement change is scheduled for Monday. The card owner is escalating the missing result now.”

A used its Friday slot. It is too late to bring C back into that window. If the remaining checks finish on Monday, A and C each account for 77 hours and B for five. The total rises to 159 hours. This scenario changes the quality of verification. It illustrates a downside, without attributing the failure to AI.

### Evidence that permits closure

Record which build and configuration reached each route. Check the original condition on the intended population and retain the result independently of the draft. Preserve an unresolved state for missing evidence. A rollback, scope change or contradictory observation should trigger reassessment.

If the unverified route creates immediate material risk, use the bank’s emergency process. Waiting until Monday is an exercise assumption.

## The cloud exception that no longer fits

Exposure management also covers identity, data access and configuration. Here the task is to decide whether a cloud security posture finding still has a valid exception. No software patch is involved.

| Fictional record | Evidence supplied |
| --- | --- |
| F1 · Cloud finding | An external share to the print supplier remains enabled on the production statement export in the recovery region. |
| E2 · Exception | The supplier may receive masked test statements from the rehearsal store only. Approval remains in date. |
| N3 · Recovery note | The fallback process now resumes from the last live export. Operations retired the rehearsal copy. |

### What a rule can settle

The destination matches and the exception has time left. The environment and data scope do not match. Keep F1 open, assign it to the storage owner and record the mismatch. An assistant should have no authority to waive an exact scope check.

### Where reading across records helps

An assistant can point the reviewer to the phrase “last live export” in N3 and the test-only limit in E2. Ask for the post-restore masking record, production authorisation and actual share configuration. An enabled share alone cannot prove a transfer or a disclosure.

> Score the assistant on whether it identifies the missing proof and directs the request to the right owner. If the rule already generates that request, the assistant has added no measurable value here.

## Would instant drafting help?

Before paying for a faster assistant, give it an impossible advantage. Assume preparing the evidence takes no time. Can the team reach the board any earlier? If a different constraint still blocks the change, address it first.

### Test the last ten urgent submissions

Use ten consecutive cases from one queue, including misses. This is a quick diagnostic. It cannot estimate return on investment. Keep times in one zone and preserve the evidence available at each decision.

| Gate | What the service owner checks |
| --- | --- |
| Inputs | When was the last essential record available? When could the reviewer start? Use the later time when review needs both. |
| Decision | Add the shortest defensible review and approval time. Compare with the real cutoff. Does a slot exist after ranking the entire queue? |
| Execution | Check the time remaining for rollout, rollback margin and independent verification. Who would wait longer if this fix moved? |

### Two ways the assistant cannot help

Suppose the final supplier record arrives at 14:01. Even with instant assembly, 35 minutes of review and 25 for approval put the submission at 15:01. Moving the board to 15:12 leaves 168 minutes until 18:00. A team needing 180 minutes for a safe change would still fall short.

> If none of the ten could move, investigate the common blocker before funding this use case. If some could move, time the competing approaches on those cases. Retain all ten in the feasibility count.

## How to test the claim in your bank

Set up a pilot on one service family. Keep production approvals under the existing process. Define what success and unacceptable error mean before anyone sees the results.

### First, compare the same underlying cases

Give separate reviewers equivalent, time-bounded records. Randomise the review route and rotate reviewers across cases. Compare current rules, rules plus an assistant, and a structured feed where available. Preserve uncertain, rejected and reopened cases. An independent reviewer should judge the decisions without knowing which route produced them.

### Then measure what reached the service

| Measure | How to keep it honest |
| --- | --- |
| Time and effort | Record eligibility, submission and verification times. Measure hands-on effort separately, including checking, corrections and supplier follow-up. |
| Safety | Review every proposed urgent downgrade and a random sample of suppressed work. Count unsupported recommendations even when someone catches them. |
| Opportunity cost | Name the displaced change and remaining time to its target. Track unresolved cases, rollbacks, failed checks and late handovers. |
| Economics | Include licence, integration, review, quality control and data handling costs. Compare with the best feasible alternative. |

A shadow comparison estimates what might move. Record actual verification in an approved live trial and check for changes in workload, calendars or staffing. A small trial cannot rule out rare severe errors [19].

> Pause on an unsupported critical clearance, sensitive data leaving an approved boundary or missing independent verification. Preserve the record, investigate and return to the existing route.

## What to build next

As AI changes how quickly teams can surface issues, the scarce resource may be a reviewer, a change slot or a trusted check. The useful investment is the one that removes the actual constraint on a service [13–17].

### First month   /   Establish the baseline

The exposure lead links findings to service owners, fix candidates and verified outcomes. Keep the age of unresolved work visible. Ask suppliers how they handle rising report volume, how they identify applicable versions and how changes reach customers. Release schedules can vary by severity [20].

### Second month   /   Test one decision

The service owner runs the pilot on mixed supplier evidence. Keep restricted records within approved boundaries. Treat external text as untrusted data. Require traceable extracts and a clear “unknown” option. Give the assistant read-only access to the minimum records it needs. Keep scheduling, exceptions and closure with named people.

### Third month   /   Choose what to scale

Fund the simpler feed if it ties the outcome at lower total cost. Expand AI only where it changes a useful decision with acceptable errors and cost. If verification is the constraint, invest there. For entities subject to EU requirements, check the applicable supplier and remediation obligations independently [18].

### Beyond the pilot   /   A service owner’s view

A future dashboard should show the next feasible fix, the evidence it still needs and the work it would displace. Let an assistant prepare alternatives with cited sources. Give the service owner a way to reject the recommendation, explain why and see what the independent check eventually found.

> Before the next change board, ask five questions. What became ready sooner? Which source supports it? Who waited longer? Did the change pass an independent check? Could a simpler process have delivered the same result?

---

[Supplier test and recorded answers](reading/README.md) · [Twenty annotated sources](RESEARCH.md) · [Run the workshop](workshop.zip) · [Pilot worksheet](pilot.md) · [Calculation method](case/README.md)

Independent analysis using synthetic cases. No named institution has endorsed this publication. The timing model uses assumptions. The separate reading exercise scores saved AI responses. Neither establishes compliance.
