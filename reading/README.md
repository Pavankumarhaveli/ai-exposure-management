# Can an assistant recognise the scope of a supplier statement?

This is a small, synthetic reading exercise. The target is one release and one profile. Each record stands alone. Lines A and B carry equal authority. No record authorises a change.

## Test design

Two separate AI sessions will receive the same prompt and records, one in forward order and one in reverse. They receive no answer key, baseline results or earlier conversation. Return the labels and line IDs verbatim. Report both attempts, including any error. Do not retry a response to improve its score. The tests are illustrative and use related models for authoring and answering. There is no independent human ground truth.

The reference key, prompts, source lines, scoring function and literal comparator are fixed before collecting responses. A full match needs the exact disposition and minimal supporting line IDs. Report unsupported affirmative answers, unflagged conflicts and cases held separately. A cautious hold can be appropriate even when it misses the reference answer.

The comparator recognises simple explicit statements and abstains on unknown or conditional wording. It is intentionally restricted. It cannot represent a mature bank’s entire rules system. No time, productivity, security outcome or business value follows from this test.

## Files

- [Prompt](prompt.txt)
- [Records](records.json) in case, A, B order
- [Expected dispositions](expected.json)
- [Rules and scoring](score.py)
