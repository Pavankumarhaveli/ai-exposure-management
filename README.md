# The last change window

<a href="the-last-change-window.pdf"><img align="right" width="210" alt="Cover showing card payments and statement exports swapping change windows" src="preview/cover.png"></a>

**When does AI get a security fix verified sooner?**

In a fictional bank, getting the card payments fix verified 72 hours sooner means waiting 72 hours longer to verify the statement export fix. Rules and AI assistance each get two changes verified on Friday. The assisted schedule protects both urgent deadlines.

**Test the supplier feed first.** In this case it matches AI. When the evidence arrives as prose, an assistant may help reconcile it. The investment question is whether that work changes a verified outcome after the reviewer checks the draft.

[**Read the 18-page white paper**](the-last-change-window.pdf) · [Download PDF](https://github.com/Pavankumarhaveli/ai-exposure-management/raw/refs/heads/main/the-last-change-window.pdf) · [Text edition](paper.md)

<br clear="right">

## Take the Friday decision

[**Download the interactive exercise**](https://github.com/Pavankumarhaveli/ai-exposure-management/raw/refs/heads/main/workshop.zip) and open `workshop.html` from the extracted folder. It works offline in a browser. No sign-in, installation or API key is needed.

[![Interactive exercise with adjustable review time and change slots. The rules and AI routes each show 87 hours open.](preview/workshop.png)](https://github.com/Pavankumarhaveli/ai-exposure-management/raw/refs/heads/main/workshop.zip)

The example assumes 32 minutes less preparation and eight extra minutes of checking. The card submission reaches the board 24 minutes earlier. Try changing the assumptions.

- **Add 13 minutes of corrections.** Does the faster draft still make Friday?
- **Give the board a third slot.** Does anyone still wait longer?
- **Move Monday’s check one hour later.** Which service misses its deadline, and by how much?
- **Set “Evidence ready” to 61 at the original cutoff.** Even instant drafting leaves the submission one minute late.

## What we actually tested

Two AI sessions each matched the answer and supporting line IDs on 12 of 12 fictional supplier records. A literal rule matched 8 of 12 and held the other four for review. One difference was a contradiction that the assistant identified explicitly. No route incorrectly confirmed coverage.

The same model family helped design the exercise. There was no independent human judge. These are 12 examples read twice. They offer no estimate of time saved or safety in production.

[**Inspect the protocol, answer key and raw responses**](reading/README.md) · [Compare each case](reading/comparison.csv)

## What the research covers

The [review of 20 sources](RESEARCH.md) follows AI-assisted work from incoming reports through code fixes, releases, enterprise decisions and verification. It separates project records, vendor comparisons, research benchmarks and supervisory guidance. The banking examples are synthetic. The timing model makes no AI calls and supplies no measured productivity claim.

| If you want to… | Start with… |
| --- | --- |
| Understand what the published numbers mean | [Evidence review](RESEARCH.md) · PDF pages 3–5 |
| Explain the banking case at a change board | [Case walkthrough](case/README.md) · PDF pages 6–12 |
| Compare an AI draft with strong rules in a cloud exception | [Worked example](paper.md#the-cloud-exception-that-no-longer-fits) · PDF page 13 |
| Evaluate an assistant on your own workflow | [Pilot worksheet](pilot.md) · [Ten-case log](feasibility.csv) · PDF pages 14–16 |
| Challenge the calculations | [Six results](case/results.csv) · [1,891 timing pairs](case/sensitivity.csv) · [Tests](case/test_model.py) |

[Pages 1–4](preview/pages-01-04.jpg) · [Pages 5–8](preview/pages-05-08.jpg) · [Pages 9–12](preview/pages-09-12.jpg) · [Pages 13–16](preview/pages-13-16.jpg) · [Pages 17–18](preview/pages-17-18.jpg) · [Publication checks](https://github.com/Pavankumarhaveli/ai-exposure-management/actions/workflows/publication.yml)

The Friday decision is independent of any bank’s actual procedures. No institution is identified in the fictional cases. The proposed pilot requires local evaluation and oversight.
