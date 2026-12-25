#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Generate pet medication dose times across days and owners."""
import argparse
from datetime import date,timedelta
def main():
    p=argparse.ArgumentParser(description="Pet medication schedule")
    p.add_argument("--pet",default="Milo"); p.add_argument("--times",default="08:00,20:00")
    p.add_argument("--days",type=int,default=3); p.add_argument("--owners",default="Alex,Sam")
    p.add_argument("--start",default="2026-12-26")
    a=p.parse_args(); owners=a.owners.split(","); k=0
    for d in range(a.days):
        day=date.fromisoformat(a.start)+timedelta(days=d)
        for t in a.times.split(","):
            print(f"{day} {t} {a.pet}: owner {owners[k%len(owners)]}"); k+=1
if __name__=="__main__": main()
