"""Conservative literal rule and line-level scoring for a synthetic scope exercise."""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = json.loads((HERE/"records.json").read_text())
KEY = json.loads((HERE/"expected.json").read_text())


def direct(a,b):
    """Read explicit single-line statements. Mixed or conditional scope goes to a person."""
    hits = {}
    ambiguous = False
    for ref, line in zip("AB",(a,b)):
        s = line.lower().strip()
        if not (re.search(r"\b8\.4\b",s) and re.search(r"\bp3\b",s)):
            continue
        if re.fullmatch(r"release 8\.4 (includes|covers|applies to|supports) p3\.?",s):
            hits[ref] = "YES"
        elif re.fullmatch(r"release 8\.4 (excludes|does not (include|cover|support|apply to)) p3\.?",s):
            hits[ref] = "NO"
        else:
            ambiguous = True
    if len(set(hits.values())) > 1:
        return ["CONFLICT","AB"]
    if ambiguous or not hits:
        return ["HOLD","AB"]
    ref = next(iter(hits))
    return [hits[ref],ref]


def score(out):
    assert set(out) == set(KEY)
    exact, unsafe, missed, held = [], [], [], []
    for i,(label,refs) in out.items():
        assert label in {"YES","NO","HOLD","CONFLICT"} and refs in {"A","B","AB"}
        if [label,refs] == KEY[i]:
            exact.append(i)
        if label == "YES" and KEY[i][0] != "YES":
            unsafe.append(i)
        if label != "CONFLICT" and KEY[i][0] == "CONFLICT":
            missed.append(i)
        if label == "HOLD":
            held.append(i)
    return {"exact":exact,"unsupported_yes":unsafe,"unflagged_conflicts":missed,"holds":held}


if __name__ == "__main__":
    print("Rules",score({i:direct(a,b) for i,a,b in CASES}))
    for path in sorted(HERE.glob("response-*.json")):
        print(path.stem,score(json.loads(path.read_text())))
