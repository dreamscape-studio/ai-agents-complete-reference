#!/usr/bin/env python3
"""Family Roster Validator — Fambot family-logistics utility.

Validate a child, school, and inbox roster CSV for gaps and duplicates
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 family_roster_validator.py --help
"""
import argparse, csv
from collections import Counter
def main():
    p=argparse.ArgumentParser(description="Validate family roster CSV. Columns: child,school,inbox,pickup_owner.")
    p.add_argument("file"); a=p.parse_args()
    rows=list(csv.DictReader(open(a.file,encoding="utf-8")))
    problems=0
    for i,r in enumerate(rows,start=2):
        for field in ("child","school","inbox","pickup_owner"):
            if not (r.get(field,"") or "").strip():
                problems+=1; print(f"line {i}: missing {field} for {r.get('child','?')}")
    dupes=[name for name,c in Counter(r.get("child","").strip() for r in rows).items() if name and c>1]
    for d in dupes: problems+=1; print(f"duplicate child row: {d}")
    inboxes=Counter(r.get("inbox","").strip() for r in rows if r.get("inbox","").strip())
    print("inbox coverage:",dict(inboxes))
    if len(inboxes)>1: print("note: school mail split across inboxes; confirm the connected inbox receives every school")
    print(f"# {problems} problem(s) in {len(rows)} roster row(s)")
if __name__=="__main__": main()
