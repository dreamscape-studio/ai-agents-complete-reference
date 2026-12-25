#!/usr/bin/env python3
"""Score replacement candidates against family-workflow requirements.

JSON input: {"weights": {"shared_briefing": 3, ...},
"candidates": {"Name": {"shared_briefing": 0-5, ...}}}. Include a
no-agent option (shared calendar + inbox rules + paper briefing).
Scores are decision aids, not proof; trial evidence outranks scores.
Ollie itself is closed (2026-11-06) and is not a candidate. Stdlib.
"""
import argparse, json

EXAMPLE = {
    "weights": {"shared_briefing": 3, "deadline_alerts": 3, "export_exit": 2, "privacy": 2, "cost": 1},
    "candidates": {
        "No-agent: calendar+rules+paper": {"shared_briefing": 3, "deadline_alerts": 4, "export_exit": 5, "privacy": 5, "cost": 5},
        "Candidate agent A": {"shared_briefing": 5, "deadline_alerts": 4, "export_exit": 2, "privacy": 3, "cost": 2},
        "Candidate agent B": {"shared_briefing": 2, "deadline_alerts": 5, "export_exit": 4, "privacy": 4, "cost": 3},
    },
}

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("json_file", nargs="?", help="scoring JSON (default: illustrative example)")
    a = p.parse_args(argv)
    d = json.load(open(a.json_file, encoding="utf-8")) if a.json_file else EXAMPLE
    weights, total_w = d["weights"], sum(d["weights"].values())
    scored = []
    for name, scores in d["candidates"].items():
        missing = [k for k in weights if k not in scores]
        value = sum(weights[k] * scores.get(k, 0) for k in weights) / (5 * total_w) * 100
        scored.append((value, name, missing))
    for value, name, missing in sorted(scored, reverse=True):
        note = f"  (missing scores treated as 0: {', '.join(missing)})" if missing else ""
        print(f"{value:5.1f}/100  {name}{note}")
    print("\nVerify the winner with a read-only trial and an export test before deep access.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
