#!/usr/bin/env python3
"""Flag pantry items expiring soon. Lines: item,YYYY-MM-DD
Example: printf "milk,2026-01-03\nrice,2027-01-01\n" | pantry_expiry.py --within-days 7
"""
import argparse,sys
from datetime import date
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--within-days",type=int,default=7)
    p.add_argument("--today",default=None); a=p.parse_args()
    today=date.fromisoformat(a.today) if a.today else date.today(); rows=[]
    for line in sys.stdin:
        if line.strip():
            item,d=line.strip().rsplit(",",1); rows.append((date.fromisoformat(d.strip()),item.strip()))
    for exp,item in sorted(rows):
        left=(exp-today).days
        if left<0: print(f"EXPIRED {item} on {exp} - bin it")
        elif left<=a.within_days: print(f"USE SOON {item} expires {exp} ({left}d) - plan a meal around it")
    print(f"Checked {len(rows)} items")
if __name__=="__main__": main()
