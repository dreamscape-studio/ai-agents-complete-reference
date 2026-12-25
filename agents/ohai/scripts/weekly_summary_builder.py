#!/usr/bin/env python3
"""Build a morning-summary-style digest from tasks. Lines: owner,task,due(YYYY-MM-DD),done(yes/no)
Example: printf "Alex,Pickup,2026-01-05,no\nSam,Bins,2026-01-05,yes\n" | weekly_summary_builder.py --today 2026-01-05
"""
import argparse,sys
from datetime import date
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--today",default=None); a=p.parse_args()
    today=date.fromisoformat(a.today) if a.today else date.today(); overdue=[]; due=[]; later=[]
    for line in sys.stdin:
        if not line.strip(): continue
        owner,task,d,done=[x.strip() for x in line.strip().split(",")]
        if done.lower()=="yes": continue
        due_date=date.fromisoformat(d); entry=f"{owner}: {task} (due {due_date})"
        (overdue if due_date<today else due if due_date==today else later).append(entry)
    for title,items in [("OVERDUE",overdue),("TODAY",due),("LATER",later)]:
        print(title+":"); [print(" - "+i) for i in items] or print(" - none")
if __name__=="__main__": main()
