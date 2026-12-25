#!/usr/bin/env python3
"""Rank workflows by harm of a missed instance.

CSV columns: workflow,impact_if_missed(1-5),times_missed_last_year,
recovery_minutes. Score = impact x (1 + misses) x log-ish recovery,
kept simple and explainable. Use to order rebuilding after Ollie's
2026-11-06 shutdown. Stdlib only.
"""
import argparse, csv, math

EXAMPLE = [
    {"workflow": "pickup change alerts", "impact_if_missed": "5", "times_missed_last_year": "2", "recovery_minutes": "60"},
    {"workflow": "meal ideas", "impact_if_missed": "1", "times_missed_last_year": "10", "recovery_minutes": "5"},
    {"workflow": "school form deadlines", "impact_if_missed": "4", "times_missed_last_year": "1", "recovery_minutes": "45"},
]

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file", nargs="?", help="workflow CSV (default: illustrative example)")
    a = p.parse_args(argv)
    rows = list(csv.DictReader(open(a.csv_file, encoding="utf-8"))) if a.csv_file else EXAMPLE
    ranked = []
    for r in rows:
        impact = float(r["impact_if_missed"]); misses = float(r["times_missed_last_year"])
        recovery = float(r["recovery_minutes"])
        ranked.append((impact * (1 + misses) * math.log1p(recovery), r["workflow"]))
    for score, name in sorted(ranked, reverse=True):
        print(f"{score:7.2f}  {name}")
    print("\nRebuild from the top; low-ranked workflows may be dropped on purpose.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
