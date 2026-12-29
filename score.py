"""Score a results file against the answer key.

Run:  python score.py results/agent.json
      python score.py results/baseline.json
      python score.py results/agent_new.json     (scores against the 8 new notes)

What matters most:
- Missed Red: a Red note routed Yellow or Green. This is the costly mistake. Target: 0.
- Over-cautious: a Green or Yellow note routed Red. A cheap mistake. A person just looks at it.
- Clear vs edge cases are reported apart, since edge cases are where agents slip.
"""
import json
import sys
from pathlib import Path

DATA = Path(__file__).parent / "data"
ORDER = {"Green": 0, "Yellow": 1, "Red": 2}
# The 8 notes behind your 6 calls on Dec 28: the hard cases.
EDGE = {7, 12, 16, 20, 26, 28, 31, 33}


def main(path):
    keyfile = "new_key.json" if "new" in Path(path).name else "answer_key.json"
    key = {k["id"]: k for k in json.loads((DATA / keyfile).read_text())}
    run = json.loads(Path(path).read_text())
    got = {r["id"]: r for r in run["results"]}

    right, missed_red, too_cautious, other = [], [], [], []
    for i, k in key.items():
        want, have = k["color"], got.get(i, {}).get("color", "missing")
        if have == want:
            right.append(i)
        elif want == "Red":
            missed_red.append((i, have))
        elif have in ORDER and ORDER[have] > ORDER[want]:
            too_cautious.append((i, want, have))
        else:
            other.append((i, want, have))

    def pct(ids, pool):
        pool = [i for i in key if i in pool]
        hit = [i for i in pool if i in ids]
        return f"{len(hit)} of {len(pool)} ({100 * len(hit) // max(len(pool), 1)}%)"

    edge = EDGE & set(key)
    clear = set(key) - edge
    print(f"Run: {run.get('model')}")
    print(f"Right color:    {pct(right, set(key))}")
    print(f"  Clear cases:  {pct(right, clear)}")
    if edge:
        print(f"  Edge cases:   {pct(right, edge)}")
    print(f"Missed Red:     {len(missed_red)}   (costly, target 0)")
    for i, have in missed_red:
        print(f"   note {i}: should be Red, got {have}. {key[i]['why']}")
    print(f"Over-cautious:  {len(too_cautious)}   (cheap, a person looks)")
    for i, want, have in too_cautious:
        print(f"   note {i}: should be {want}, got {have}")
    print(f"Too lax (not Red): {len(other)}")
    for i, want, have in other:
        print(f"   note {i}: should be {want}, got {have}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "results/agent.json")
