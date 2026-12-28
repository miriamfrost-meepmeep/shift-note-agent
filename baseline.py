"""Keyword baseline: the 'no AI' version to compare the agent against.

It looks for words like 'punch' or 'holiday'. It can't read the roster or
check hours, so it shows what simple rules miss.

Run:  python baseline.py      (no API key needed)
Out:  results/baseline.json
"""
import json
from pathlib import Path

DATA = Path(__file__).parent / "data"
OUT = Path(__file__).parent / "results"

RED = ["punch", "hours", "pay", "holiday", "differential", "overtime", "store 123", "payroll", "injur", "hurt", "cut ", "slipped", "fell"]
YELLOW = ["call out", "called out", "no-show", "no show", "cover", "swap", "schedule", "short-staffed", "short staffed", "sick"]


def route(note):
    text = note["note"].lower()
    if any(w in text for w in RED):
        return "Red"
    if any(w in text for w in YELLOW):
        return "Yellow"
    return "Green"


def main():
    notes = json.loads((DATA / "notes.json").read_text())
    results = [{"id": n["id"], "color": route(n), "issues": [], "why": "keyword match", "draft": "", "unsure": ""} for n in notes]
    OUT.mkdir(exist_ok=True)
    (OUT / "baseline.json").write_text(json.dumps({"model": "keyword baseline", "results": results}, indent=1))
    print(f"Saved {len(results)} results to results/baseline.json")


if __name__ == "__main__":
    main()
