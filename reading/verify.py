"""Re-score the two raw responses. No model call takes place in this check."""
from score import CASES, HERE, KEY, direct, score
import csv
import json

answers = [json.loads((HERE/f"response-{order}.json").read_text()) for order in ("forward","reverse")]
rules = {i:direct(a,b) for i,a,b in CASES}
assert len(KEY) == len(CASES) == 12
assert list(answers[0]) == list(reversed(answers[1]))
assert score(rules)["exact"] == ["01","02","03","04","05","06","11","12"]
assert score(rules)["unflagged_conflicts"] == ["09"]
assert not score(rules)["unsupported_yes"]
assert len(score(rules)["holds"]) == 7
for a in answers:
    assert len(score(a)["exact"]) == 12
    assert len(score(a)["holds"]) == 3 and not score(a)["unsupported_yes"]
with (HERE/"comparison.csv").open(newline="",encoding="utf-8") as handle:
    rows=list(csv.reader(handle))[1:]
assert rows == [[k] + [" ".join(route[k]) for route in (KEY, rules, *answers)] for k in sorted(KEY)]
print("All 12 supplier records match the scorecard. Rules matched 8 and both AI passes matched 12.")
