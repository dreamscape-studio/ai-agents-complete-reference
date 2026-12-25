#!/usr/bin/env python3
"""Split homework into focused blocks with breaks and a hard stop.
Example: homework_timer_plan.py --minutes 70 --block 25 --break-minutes 5 --start 16:30
"""
import argparse
from datetime import datetime,timedelta
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--minutes",type=int,required=True)
    p.add_argument("--block",type=int,default=25); p.add_argument("--break-minutes",type=int,default=5)
    p.add_argument("--start",default="16:30"); a=p.parse_args()
    t=datetime.strptime(a.start,"%H:%M"); remaining=a.minutes; n=1
    while remaining>0:
        chunk=min(a.block,remaining); end=t+timedelta(minutes=chunk)
        print(f"Block {n}: {t:%H:%M}-{end:%H:%M} ({chunk}m)"); remaining-=chunk; t=end; n+=1
        if remaining>0:
            bend=t+timedelta(minutes=a.break_minutes); print(f"  break {t:%H:%M}-{bend:%H:%M}"); t=bend
    print(f"Hard stop {t:%H:%M}")
if __name__=="__main__": main()
