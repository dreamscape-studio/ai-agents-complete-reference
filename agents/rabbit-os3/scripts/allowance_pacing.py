#!/usr/bin/env python3
"""Distribute weighted tasks across allowance-week days, keeping a reserve.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, sys
def main():
    p=argparse.ArgumentParser(description="Pace weighted tasks across a week")
    p.add_argument("tasks",help="file: one 'weight name' per line"); p.add_argument("--days",type=int,default=5); p.add_argument("--reserve-percent",type=float,default=20); a=p.parse_args()
    items=[]
    for line in open(a.tasks,encoding="utf-8"):
        if line.strip():
            w,name=line.split(None,1); items.append((float(w),name.strip()))
    total=sum(w for w,_ in items); budget=total*(1-a.reserve_percent/100)/a.days
    day=1; used=0.0
    for w,name in sorted(items,reverse=True):
        if used+w>budget and day<a.days: day+=1; used=0.0
        used+=w; print(f"day {day}: {name} (weight {w:g})")
    print(f"reserve held: {a.reserve_percent:g}% of total weight {total:g}")
    return 0
if __name__=="__main__": sys.exit(main())
