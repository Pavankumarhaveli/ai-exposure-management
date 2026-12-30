# Evidence review · AI and exposure management

[White paper](the-last-change-window.pdf) · [Model assumptions](case/README.md) · [Pilot worksheet](pilot.md)

## What question did we ask?

Where is there credible evidence that AI changes vulnerability management work? Which observations get us as far as a verified change to the service a customer uses?

The 20 sources below were selected in December 2026. This is a targeted comparison of public evidence, not a systematic review or a census of tools. It includes project and platform reports, industry analyses, a systematic review, academic papers and preprints, sector guidance and an EU legal text. The numbered references match the PDF.

Searches paired AI or LLM with terms including vulnerability management, report quality, patch consumption, capacity allocation, triage, analyst correction, verified remediation, enterprise deployment and banking resilience. Preference went to first-party records with an identifiable unit and endpoint, evidence that challenges the thesis, and guidance from the bodies responsible for it. We excluded repeated press coverage, untraceable statistics and claims that rely solely on product descriptions. Where only a section, abstract or indexed extract was available, the claim is limited to that material.

## How far does each result go?

| Question | Best evidence in this set | What remains to be established locally |
| --- | --- | --- |
| Does AI help surface real issues? | Mozilla, GitHub and Anthropic [1–3] connect some findings to fixes or releases. | The fraction applicable to the institution’s deployed variants. |
| What happens to workload? | Mixed-quality intake, a growing stock of unresolved reports and selective enrichment [4–6]. | How many distinct service changes enter each team’s queue and how old the open cases are. Trends alone cannot establish AI causation. |
| Can engineering move faster? | GitHub reports faster fixes in a code review workflow [7]. Microsoft illustrates a non-AI way to trim duplicate work [8]. | Time to approved change, plus review, rework and verification costs. |
| Can an assistant prioritise safely? | Controlled benchmarks and a hybrid triage design [9–10]. | Cases lost from the queue, local business impact and decision quality when inputs conflict. |
| How much do people contribute? | An editing study and a live operations study [11–12] describe different human outcomes. | Effort and error rates in this workflow, including false confidence and missing facts. |
| Is verification already on the agenda? | Research and industry analyses [13–15] and sector guidance [16–17] already cover validation and capacity. | Which case moved across a real constraint and what work it displaced. |
| Who verifies the outcome? | Legal text, evaluation guidance and an actual release policy [18–20] address different parts of this question. | The specific entity’s obligations, approval roles, production checks and supplier arrangements. |

## What the paper contributes

The closest prior work already discusses the flow of work from discovery to a tested fix. The additional exercise holds the change calendar and ordering policy constant, substitutes a strong deterministic alternative, and counts consequences for **every waiting service**. Two changes can be verified on Friday in either route. Which two changes they are, whether each meets its own target and what happens on Monday are the points to test.

Three observations would weaken the case for this investment. An existing feed delivers the same verified outcome more cheaply. The review queue absorbs the time saved. Alternatively, a change to the approval calendar makes the timing advantage disappear. Each can be tested before a bank buys or scales an assistant.

No timing in the model comes from these publications. A scanner alert, a report, a merge, a release, an incident and a verified service change are different units. Combining their percentages into an industry-wide effect would be misleading.

## Evidence produced for this paper

The [supplier reading exercise](reading/README.md) scores two saved responses against a key committed in advance. It tests whether a short, ambiguous record supports a specific conclusion. The author designed the examples, answer key and simple comparator. No human adjudicated the cases independently. The [Friday calculation](case/README.md) asks a separate question about elapsed time. It never uses the reading scores as an estimate of minutes saved.

## Annotated references

### 01 · GitHub and Microsoft

[Maintainers don’t need more AI bug reports. They need fixes.](https://github.blog/open-source/maintainers/maintainers-dont-need-more-ai-bug-reports-they-need-fixes/) · 2026 · Participating projects and What we learned

Six projects. The pilot records 9,791 leads, 99 reports, 55 fixes and 14 fixes released by 15 November.

**Interpretation.** Pilot with human review and multiple selection steps. It supplies no false-positive rate or bank deployment count.

### 02 · Bobby Holley, Mozilla

[The zero-days are numbered](https://blog.mozilla.org/en/firefox/privacy-security/ai-security-zero-day-vulnerabilities/) · 2026 · Firefox 150 release, opening paragraphs

Mozilla reports shipping fixes in Firefox 150 for 271 vulnerabilities found in an AI evaluation.

**Interpretation.** Strong evidence that discovery can reach a release. The finding unit, project and evaluation period differ from [1].

### 03 · Anthropic

[OSS Scanner · Early results and updates](https://www.anthropic.com/research/oss-scanner-dec-2026) · 2026 · Patch rates and footnote 2

Of 85,077 reports by 15 December, 21,337 matched public fixes. These are report counts.

**Interpretation.** Vendor data matched by IDs in commits or releases and by code changes. Missing public evidence is not proof that a defect remained live.

### 04 · Jupyter Security Council

[Jupyter Security Council updates](https://blog.jupyter.org/posts/2026/jupyter-security-council-updates/) · 2026 · 2026 in numbers, 16 October snapshot

Of 181 reports, 88 were invalid or duplicates and 32 had been fixed and published.

**Interpretation.** The first category combines two different outcomes. The snapshot includes submissions of all origins.

### 05 · HackerOne

[The Exposure Debt Benchmark](https://www.hackerone.com/blog/exposure-management-find-to-fix-gap-2026) · 2026 · Why is the vulnerability backlog growing?

From 2024 to 2026, average resolution fell from 135 to 62 days as open valid reports grew 131%.

**Interpretation.** The time statistic describes resolved work. A platform trend cannot isolate AI’s effect or establish a bank-specific backlog.

### 06 · NIST

[NIST updates NVD operations to address record CVE growth](https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth) · 2026 · Opening and New prioritization criteria

Submissions rose 263% between 2020 and 2025. NIST describes a shift to selective enrichment.

**Interpretation.** Evidence of strain on a public data source. The trend predates many current systems and does not identify the contribution of AI.

### 07 · GitHub

[Found means fixed · Copilot Autofix](https://github.blog/news-insights/product-news/secure-code-more-than-three-times-faster-with-copilot-autofix/) · 2024 · Keep new vulnerabilities out of code

GitHub reported 28 minutes to automatic commit versus 90 for manual alert resolution, both medians.

**Interpretation.** The endpoint is a code change. Adoption and case selection could differ. The report does not measure verification on a running service.

### 08 · Microsoft

[Three lessons from frontier AI vulnerability research](https://www.microsoft.com/en-us/security/blog/2026/10/07/3-lessons-from-frontier-ai-vulnerability-research/) · 2026 · Shift 1, duplicate findings

One project reported about 45% fewer duplicate findings in repeat scans using deterministic methods.

**Interpretation.** A reason to compare against strong rules. The scale and number of observations are not specified.

### 09 · Al Haddad et al.

[Prompting the Priorities](https://arxiv.org/pdf/2510.18508#page=7) · Preprint · arXiv 2510.18508, figure 3 and PDF p. 11

Across 384 cases, the best F1 scores were 0.79 for exploitation and 0.43 for a synthetic mission impact measure.

**Interpretation.** F1 combines precision and recall. Benchmark labels are not evidence of business impact inside a real organisation.

### 10 · Arifin et al.

[Agentic AI for Adaptive Software Vulnerability Management](https://arxiv.org/abs/2605.01739) · Preprint · arXiv 2605.01739, abstract

One example narrows 3,983 scanner findings to 82 high-priority entries through a hybrid workflow.

**Interpretation.** Selected queue size measures filtering. It does not measure eliminated risk or the safety of excluded cases.

### 11 · Kramer et al.

[Integrating Large Language Models into Security Incident Response](https://www.usenix.org/system/files/soups2025-kramer.pdf#page=10) · SOUPS 2025 · Table 5, PDF p. 10

For 33 of 75 drafts, editors reported at least a moderate amount of factual correction.

**Interpretation.** This is self-reported editing of incident summaries. It motivates timing review, without assigning an error rate to a vulnerability workflow.

### 12 · Bono, Grana and Xu

[Generative AI and Security Operations Center Productivity](https://arxiv.org/pdf/2411.03116#page=4) · Preprint · arXiv 2411.03116, §2.1 and table 2

Adoption was associated with a 30.13% reduction in mean incident resolution time in month three.

**Interpretation.** The 95,522 incidents came from an observational study. The main analysis considered incidents resolved within 12 hours. Security incidents and service fixes have different endpoints.

### 13 · Akrami, Malkawi and Alhajj

[Large Language Models and Agentic AI for Vulnerability Management](https://doi.org/10.1111/exsy.70437) · 2026 · Systematic review, validation depth and table 11

A review of 53 studies distinguishes proposed actions from evidence of their security effects.

**Interpretation.** A framework for judging what has been validated. It does not supply the duration of any step in this case.

### 14 · Jules Czarniak, Mandiant

[Demystifying AI Exploits: A Blueprint for AI-Assisted Vulnerability Management](https://cloud.google.com/blog/topics/threat-intelligence/ai-assisted-vulnerability-management) · Enterprise vulnerability management · Track 1

The blueprint describes enterprise triage, combining context and reducing reviewer burden.

**Interpretation.** Practitioner design guidance. This paper adds a fixed deadline, explicit displacement and a non-AI comparison.

### 15 · Cloud Security Alliance AI Safety Initiative

[The Disclosure Bottleneck: When AI Discovery Outpaces Patch Consumption](https://labs.cloudsecurityalliance.org/research/csa-whitepaper-ai-vulnerability-disclosure-bottleneck-202611/) · 2026 · Executive summary and patch consumption capacity

The paper argues that the ability to absorb, test and deploy fixes can constrain progress.

**Interpretation.** Industry analysis. The shift in constraint is prior work. The Friday case tests a specific consequence.

### 16 · Bank of England, PRA and FCA

[Effective practices · Cyber risk and resilience management relating to AI](https://www.bankofengland.co.uk/prudential-regulation/publication/2026/november/effective-practices-cyber-risk-and-resilience-management-relating-to-artificial-intelligence) · 2026 · §§1.2, 1.9, 3.4–3.6 and 6.4–6.6

The paper discusses prioritisation, validation, remediation and recovery under increased demand.

**Interpretation.** UK comparator. Section 1.2 differentiates these practices from formal expectations. They are not Dutch law.

### 17 · FS-ISAC

[Preparing the Enterprise for AI-Enabled Vulnerability Discovery](https://www.fsisac.com/knowledge/ai/updated-preparing-the-enterprise-for-ai-enabled-vulnerability-discovery) · Updated sector advisory · §§3–5 and 10

The advisory links faster response to sustained investment, operating capacity and ownership.

**Interpretation.** Financial-sector recommendations. Use the questions to stress-test capacity. Do not import an external service level without local analysis.

### 18 · European Commission

[Delegated Regulation (EU) 2024/1774](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02024R1774-20240625) · Article 10(2)(c) and (f)–(h)

The provisions address supplier handling, prioritisation, verification and tracking of remediation.

**Interpretation.** For entities subject to those provisions. Neither an AI mandate nor a prescription for this model, deadline or approval process.

### 19 · NIST

[Artificial Intelligence Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf#page=34) · 2023 · MEASURE 2.1 and 2.3–2.5, PDF p. 34

The framework describes evaluation under deployment-like conditions and ongoing monitoring.

**Interpretation.** Voluntary guidance. The trial, sampling and stop conditions in this paper are proposed design choices.

### 20 · OpenSSL

[Security release policy changes](https://openssl-library.org/post/2026-12-10-security-release-policy/) · 2026 · Patch release schedule

The project distinguishes expedited higher-severity fixes from scheduled lower-severity releases.

**Interpretation.** An example of a real scheduling policy. It does not establish how a bank should schedule individual deployments.
