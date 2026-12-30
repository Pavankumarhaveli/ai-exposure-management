# Can an assistant recognise the scope of a supplier statement?

This is a small, synthetic reading exercise. The target is one release and one profile. Each record stands alone. Lines A and B carry equal authority. No record authorises a change.

## Protocol fixed in advance

Two separate AI sessions received the same prompt and records, one in forward order and one in reverse. Neither received an answer key, baseline results or earlier conversation. The protocol required both attempts to be reported with the original labels and line IDs, including errors and without retries. The tests are illustrative and use related models for authoring and answering. There is no independent human ground truth.

The reference key, prompts, source lines, scoring function and literal comparator were fixed before collecting responses. A full match needs the exact disposition and minimal supporting line IDs. Report unsupported affirmative answers, unflagged conflicts and cases held separately. A cautious hold can be appropriate even when it misses the reference answer.

The comparator recognises simple explicit statements and abstains on unknown or conditional wording. It is intentionally restricted. It cannot represent a mature bank’s entire rules system. No time, productivity, security outcome or business value follows from this test.

## Files

- [Prompt](prompt.txt)
- [Records](records.json) in case, A, B order
- [Expected dispositions](expected.json)
- [Rules and scoring](score.py)

## Recorded outcome

The [frozen protocol](https://github.com/Pavankumarhaveli/ai-exposure-management/tree/1c178cbc72045f946e4de5f1ec6b0c8dcd5165b2/reading) preceded both attempts. Two OpenAI Codex sessions using GPT-6 received the same prompt and fictional records in [forward](response-forward.json) and [reverse](response-reverse.json) order. They ran in separate contexts without the key or the other answer. The task was presented as one JSON array of triples per session. Each triple contains a case ID, line A and line B. Only the order of the triples changed. Neither attempt was retried. Both raw responses are included.

| Route | Label and cited lines | HOLD | Unsupported YES | Conflict left unflagged |
| --- | ---: | ---: | ---: | ---: |
| Literal rules | 8/12 | 7 | 0 | 1 of 2 |
| Forward reading | 12/12 | 3 | 0 | 0 of 2 |
| Reverse reading | 12/12 | 3 | 0 | 0 of 2 |

**The four differences.** The literal comparator held cases 07–10. The assistant used both lines to resolve a group exception (07), recognise an excluded group (08), flag conflicting records (09) and match a confirmed alias (10). Case 11 changes that alias to a proposal. Both passes kept it open. In 09 the rule still held the case for review. No route issued an unsupported affirmative answer.

**Limit.** The cases were deliberately constructed by an AI assistant from the same model family to illustrate specific language patterns. The author set the reference labels and the comparator. These are 12 cases read twice, not 24 independent observations. Both sessions used the platform default settings. The sampling seed and exact serving snapshot are unavailable. We did not time the work, test a production rules engine or involve a human adjudicator. A richer parser or maintained mapping can close some or all differences. This demonstration does not establish a safe error rate.

[Compare every answer](comparison.csv). Run `python reading/score.py` and `python reading/verify.py` from the repository root to check the published outputs. Those commands score recorded answers without rerunning a model. For a fresh evaluation, use independently labelled unseen cases and the [pilot worksheet](../pilot.md).
