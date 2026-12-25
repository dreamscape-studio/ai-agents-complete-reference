#!/usr/bin/env python3
"""Weekly pickup roster with backups and leave-by times.
Example: pickup_roster.py --adults Alex,Sam --pickup 15:30 --travel-minutes 20
"""
import argparse
from datetime import datetime,timedelta
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--adults",required=True)
    p.add_argument("--pickup",default="15:30"); p.add_argument("--travel-minutes",type=int,default=15)
    p.add_argument("--days",default="Mon,Tue,Wed,Thu,Fri"); a=p.parse_args()
    adults=[x.strip() for x in a.adults.split(",")]; leave=(datetime.strptime(a.pickup,"%H:%M")-timedelta(minutes=a.travel_minutes)).strftime("%H:%M")
    for i,day in enumerate(a.days.split(",")):
        owner=adults[i%len(adults)]; backup=adults[(i+1)%len(adults)] if len(adults)>1 else "none - arrange authorised collector"
        print(f"{day.strip()}: pickup {a.pickup}, leave by {leave}, owner {owner}, backup {backup}")
if __name__=="__main__": main()
