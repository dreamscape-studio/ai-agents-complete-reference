#!/usr/bin/env python3
"""Find free gaps in a simple busy-times CSV (start,end HH:MM).

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,csv,sys
from datetime import datetime
p=argparse.ArgumentParser(description="Find calendar gaps >= N minutes from busy CSV")
p.add_argument("csvfile",help="CSV with start,end columns HH:MM (or - for stdin)")
p.add_argument("--min-minutes",type=int,default=30)
p.add_argument("--day-start",default="07:00"); p.add_argument("--day-end",default="22:00")
a=p.parse_args()
f=sys.stdin if a.csvfile=="-" else open(a.csvfile,newline="")
busy=sorted((r["start"],r["end"]) for r in csv.DictReader(f))
def m(t): h,mi=map(int,t.split(":")); return h*60+mi
cur=m(a.day_start)
for s,e in busy+[(a.day_end,a.day_end)]:
    if m(s)-cur>=a.min_minutes: print(f"Free {cur//60:02d}:{cur%60:02d}-{s} ({m(s)-cur} min)")
    cur=max(cur,m(e))
