#!/usr/bin/env python3
"""List the next N weekly/monthly occurrences from a start date. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,calendar
from datetime import date,timedelta
def main():
    p=argparse.ArgumentParser(description="List next N weekly or monthly dates from a start date.")
    p.add_argument("start"); p.add_argument("--every",choices=["weekly","monthly"],default="weekly")
    p.add_argument("--count",type=int,default=6); a=p.parse_args(); d=date.fromisoformat(a.start)
    for _ in range(a.count):
        print(d.isoformat())
        if a.every=="weekly": d+=timedelta(days=7)
        else:
            y=d.year+(d.month==12); m=d.month%12+1
            d=date(y,m,min(d.day,calendar.monthrange(y,m)[1]))
    return 0
if __name__=="__main__": raise SystemExit(main())
