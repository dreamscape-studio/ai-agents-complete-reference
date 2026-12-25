#!/usr/bin/env python3
"""Score inbox CSV (sender,subject,deadline_days) by urgency for decision shortlist.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,csv
p=argparse.ArgumentParser(description="Rank inbox items by deadline urgency")
p.add_argument("csvfile"); p.add_argument("--top",type=int,default=5)
a=p.parse_args(); rows=list(csv.DictReader(open(a.csvfile,newline="")))
def score(r):
    d=int(r.get("deadline_days") or 99)
    return (0 if d<=1 else 1 if d<=3 else 2, d)
for r in sorted(rows,key=score)[:a.top]:
    print(f"[{r.get('deadline_days','?')}d] {r['sender']}: {r['subject']} -> draft reply, do not send")
