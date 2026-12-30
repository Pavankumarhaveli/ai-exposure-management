"""A planning exercise with assumed timings. No model, scanner or operational data."""
from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parent
CASE = json.loads((ROOT / "friday.json").read_text(encoding="utf-8"))


def plan(saved=32, extra=8, rework=0, passes=True, *, slots=None, cutoff=None, monday_delay=0):
    """The change board allocates slots by A/B/C priority at the inclusive cutoff."""
    slots = CASE["slots"] if slots is None else slots
    cutoff = CASE["cutoff_minutes"] if cutoff is None else cutoff
    values = (saved, extra, rework, slots, cutoff, monday_delay)
    if not (all(type(x) is int for x in values) and type(passes) is bool
            and 0 <= saved <= 60 and 0 <= extra <= 30 and 0 <= rework <= 40
            and monday_delay in (0, 1) and 1 <= slots <= 3 and 100 <= cutoff <= 160):
        raise ValueError("Outside exercise range")
    ready = {r["id"]: r["ready"] for r in CASE["changes"]}
    ready["A"] = (CASE["proof_minutes"] - saved + CASE["review_minutes"]
                  + extra + rework + CASE["approval_minutes"])
    selected = [k for k,t in ready.items() if t <= cutoff][:slots]
    checked = [k for k in selected if k != "A" or passes]
    # A missed or inconclusive item is assumed independently verified on Monday.
    hours = {k: CASE["friday_check_hours"] if k in checked else CASE["next_check_hours"] + monday_delay
             for k in ready}
    targets = sum(hours[c["id"]] <= c["target_hours"] for c in CASE["changes"])
    overdue = {r["id"]:max(0, hours[r["id"]] - r["target_hours"]) for r in CASE["changes"]}
    return dict(ready=ready["A"], selected="".join(selected), verified="".join(checked),
                **hours, total=sum(hours.values()), on_time=targets,
                urgent_on_time=sum(overdue[k] == 0 for k in "AB"),
                late_A=overdue["A"], late_B=overdue["B"], late_C=overdue["C"])


def cases():
    for title, *inputs in CASE["scenarios"]:
        yield {"approach": title, **plan(*inputs)}


def grid():
    for saved in range(61):
        for extra in range(31):
            row = plan(saved, extra)
            yield dict(saved=saved, extra=extra, ready=row["ready"],
                       selected=row["selected"], on_time=row["on_time"])


def save(filename, rows):
    with (ROOT / filename).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    outcomes = list(cases())
    sweep = list(grid())
    save("results.csv",outcomes)
    save("sensitivity.csv",sweep)
    for item in outcomes:
        print(item)
    print("Friday card selections", sum("A" in r["selected"] for r in sweep), "of",len(sweep))
