#!/usr/bin/env python3
"""Check an action against a simple approval matrix CSV: action,level.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,csv,sys
p=argparse.ArgumentParser(description="Look up approval level for an action")
p.add_argument("csvfile"); p.add_argument("--action",required=True)
a=p.parse_args()
for r in csv.DictReader(open(a.csvfile,newline="")):
    if r["action"].strip().lower()==a.action.strip().lower():
        print(f"{r['action']}: {r['level']}"); sys.exit(0)
print("NOT IN MATRIX: default to ask-first"); sys.exit(1)
