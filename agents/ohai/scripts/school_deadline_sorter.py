#!/usr/bin/env python3
"""Sort school deadlines and show buffer targets. Input lines: YYYY-MM-DD,item,child
Example: echo "2026-01-20,Trip slip,Mia" | school_deadline_sorter.py --buffer-days 2
"""
import argparse,sys
from datetime import date,timedelta
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--buffer-days",type=int,default=2)
    p.add_argument("--today",default=None,help="YYYY-MM-DD, default today"); a=p.parse_args()
    today=date.fromisoformat(a.today) if a.today else date.today(); rows=[]
    for line in sys.stdin:
        line=line.strip()
        if not line: continue
        d,item,*rest=line.split(","); due=date.fromisoformat(d.strip())
        rows.append((due,item.strip(),rest[0].strip() if rest else ""))
    for due,item,child in sorted(rows):
        target=due-timedelta(days=a.buffer_days); left=(due-today).days
        flag="OVERDUE" if left<0 else ("ACT NOW" if today>=target else "ok")
        print(f"{due} ({left}d left, target {target}) [{flag}] {item} - {child}")
if __name__=="__main__": main()
