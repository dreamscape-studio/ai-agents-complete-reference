#!/usr/bin/env python3
"""Find gaps fitting a workout plus preparation time (general scheduling).

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,csv
p=argparse.ArgumentParser(description="Gaps fitting session+prep from busy CSV start,end")
p.add_argument("csvfile"); p.add_argument("--session",type=int,default=45)
p.add_argument("--prep",type=int,default=15); p.add_argument("--day-end",default="21:00")
a=p.parse_args(); need=a.session+a.prep
def m(t): h,mi=map(int,t.split(":")); return h*60+mi
busy=sorted((r["start"],r["end"]) for r in csv.DictReader(open(a.csvfile,newline="")))
cur=m("06:00"); found=0
for s,e in busy+[(a.day_end,a.day_end)]:
    if m(s)-cur>=need:
        print(f"Slot {cur//60:02d}:{cur%60:02d}-{s} fits {a.session} min session + {a.prep} min prep"); found+=1
    cur=max(cur,m(e))
print(f"{found} slot(s). General scheduling only; not exercise prescription.")
