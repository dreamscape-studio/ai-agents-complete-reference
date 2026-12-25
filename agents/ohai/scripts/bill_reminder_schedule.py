#!/usr/bin/env python3
"""List upcoming bill reminders. Lines: name,due_day,usual_amount. Reminders only; payment stays human.
Example: printf "Rent,1,1200\nPower,15,90\n" | bill_reminder_schedule.py --months 2
"""
import argparse,calendar,sys
from datetime import date,timedelta
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--months",type=int,default=2)
    p.add_argument("--remind-days",type=int,default=3); p.add_argument("--today",default=None); a=p.parse_args()
    today=date.fromisoformat(a.today) if a.today else date.today(); bills=[]
    for line in sys.stdin:
        if line.strip():
            n,d,amt=line.strip().split(","); bills.append((n.strip(),int(d),float(amt)))
    out=[]
    for offset in range(a.months+1):
        y=today.year+(today.month-1+offset)//12; m=(today.month-1+offset)%12+1
        for n,d,amt in bills:
            due=date(y,m,min(d,calendar.monthrange(y,m)[1]))
            if due>=today: out.append((due-timedelta(days=a.remind_days),due,n,amt))
    for remind,due,n,amt in sorted(out): print(f"Remind {remind}: {n} due {due}, usual {amt:.2f} (pay it yourself)")
if __name__=="__main__": main()
