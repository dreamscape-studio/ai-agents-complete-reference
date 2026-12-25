#!/usr/bin/env python3
"""Inventory family workflows once carried by Ollie (shut down 2026-11-06).

Reads a CSV with columns workflow,frequency_per_week,owner,criticality
(criticality 1-5) and prints a harm-ranked inventory. Without a file,
prints a small illustrative example. Standard library only; no network.
"""
import argparse, csv, sys

EXAMPLE = [
    {"workflow": "morning family briefing", "frequency_per_week": "7", "owner": "both partners", "criticality": "4"},
    {"workflow": "school form deadline alerts", "frequency_per_week": "1", "owner": "parent A", "criticality": "5"},
    {"workflow": "grocery list additions", "frequency_per_week": "5", "owner": "whoever shops", "criticality": "2"},
    {"workflow": "pickup change alerts", "frequency_per_week": "2", "owner": "parent B", "criticality": "5"},
]

def load(path):
    if not path:
        return EXAMPLE
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file", nargs="?", help="CSV: workflow,frequency_per_week,owner,criticality")
    p.add_argument("--min-criticality", type=int, default=1, help="only show workflows at or above this criticality")
    a = p.parse_args(argv)
    rows = []
    for r in load(a.csv_file):
        try:
            freq = float(r["frequency_per_week"]); crit = int(r["criticality"])
        except (KeyError, ValueError):
            print(f"skipping malformed row: {r}", file=sys.stderr); continue
        if crit >= a.min_criticality:
            rows.append((crit * freq, crit, freq, r.get("workflow", "?"), r.get("owner", "?")))
    rows.sort(reverse=True)
    print(f"{'score':>6} {'crit':>4} {'/week':>5}  workflow (owner)")
    for score, crit, freq, name, owner in rows:
        print(f"{score:6.1f} {crit:4d} {freq:5.1f}  {name} ({owner})")
    print(f"\n{len(rows)} workflow(s). Rebuild highest scores first; a missed high-criticality job is the migration risk.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
