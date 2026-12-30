# The last change window

<a href="the-last-change-window.pdf"><img align="right" width="210" alt="Cover showing card payments and statement exports swapping change windows" src="preview/cover.png"></a>

**When does AI get a security fix verified sooner?**

A bank has three changes and two slots before the weekend. An AI assistant saves the card payments team 24 minutes. Its fix is verified 72 hours earlier. Statement export waits 72 hours longer.

Was that a good decision? The answer depends on whose deadline mattered, what the reviewer checked and whether a simpler change could have done the same job.

[**Read the 16-page white paper**](the-last-change-window.pdf) · [Download PDF](https://github.com/Pavankumarhaveli/ai-exposure-management/raw/refs/heads/main/the-last-change-window.pdf) · [Text edition](paper.md)

<br clear="right">

## Take the Friday decision

[**Download the interactive exercise**](https://github.com/Pavankumarhaveli/ai-exposure-management/raw/refs/heads/main/workshop.zip) and open `workshop.html` from the extracted folder. It works offline in a browser. No sign-in, installation or API key is needed.

[![Interactive exercise with adjustable review time and change slots. The rules and AI routes each show 87 hours open.](preview/workshop.png)](https://github.com/Pavankumarhaveli/ai-exposure-management/raw/refs/heads/main/workshop.zip)

Try three decisions before reading the case.

- **Add 13 minutes of corrections.** Does the faster draft still make Friday?
- **Give the board a third slot.** Does anyone still wait longer?
- **Move Monday’s check one hour later.** Does the improvement in deadlines met survive?

## What the research covers

The [review of 20 sources](RESEARCH.md) follows AI-assisted work from incoming reports through code fixes, releases, enterprise decisions and verification. It separates project records, vendor comparisons, research benchmarks and supervisory guidance. The banking examples are synthetic. The timing model makes no AI calls and supplies no measured productivity claim.

| If you want to… | Start with… |
| --- | --- |
| Understand what the published numbers mean | [Evidence review](RESEARCH.md) · PDF pages 3–5 |
| Explain the banking case at a change board | [Case walkthrough](case/README.md) · PDF pages 6–11 |
| Compare an AI draft with strong rules in a cloud exception | [Worked example](paper.md#the-cloud-exception-that-no-longer-fits) · PDF page 12 |
| Evaluate an assistant on your own workflow | [Pilot worksheet](pilot.md) · PDF pages 13–14 |
| Challenge the calculations | [Six results](case/results.csv) · [1,891 timing pairs](case/sensitivity.csv) · [Tests](case/test_model.py) |

[Pages 1–4](preview/pages-01-04.jpg) · [Pages 5–8](preview/pages-05-08.jpg) · [Pages 9–12](preview/pages-09-12.jpg) · [Pages 13–16](preview/pages-13-16.jpg) · [Publication checks](https://github.com/Pavankumarhaveli/ai-exposure-management/actions/workflows/publication.yml)

The Friday decision is independent of any bank’s actual procedures. No institution is identified in the fictional cases. The proposed pilot requires local evaluation and oversight.
