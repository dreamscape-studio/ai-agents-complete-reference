#!/usr/bin/env python3
"""Upcoming birthdays with gift lead time. Lines: name,MM-DD,ceiling
Example: printf "Mia,01-20,30\nSam,12-25,50\n" | birthday_tracker.py --within-days 60
"""
import argparse,sys
from datetime import date
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--within-days",type=int,default=60)
    p.add_argument("--today",default=None); a=p.parse_args()
    today=date.fromisoformat(a.today) if a.today else date.today(); out=[]
    for line in sys.stdin:
        if line.strip():
            name,md,ceiling=line.strip().split(","); m,d=map(int,md.split("-"))
            nxt=date(today.year,m,d)
            if nxt<today: nxt=date(today.year+1,m,d)
            out.append(((nxt-today).days,nxt,name.strip(),ceiling.strip()))
    for left,nxt,name,ceiling in sorted(out):
        if left<=a.within_days: print(f"{nxt} ({left}d): {name}, ceiling {ceiling} - buy by day {max(left-7,0)} from now")
if __name__=="__main__": main()
