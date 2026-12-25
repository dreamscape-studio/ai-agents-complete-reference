#!/usr/bin/env python3
"""Forecast when a credit pool runs out from dated usage entries."""
import argparse,sys

import datetime
def main():
    p=argparse.ArgumentParser(description="Forecast credit exhaustion from usage entries like 2026-12-01=450.")
    p.add_argument("--remaining",type=float,required=True,help="credits remaining now")
    p.add_argument("--usage",action="append",required=True,metavar="DATE=CREDITS",help="dated usage entry; repeatable")
    a=p.parse_args(); rows=[]
    for raw in a.usage:
        d,c=raw.rsplit("=",1); rows.append((datetime.date.fromisoformat(d),float(c)))
    rows.sort(); span=max(1,(rows[-1][0]-rows[0][0]).days+1); daily=sum(c for _,c in rows)/span
    print(f"entries={len(rows)} span_days={span} avg_per_day={daily:.1f}")
    if daily>0: print(f"days_left={a.remaining/daily:.1f} exhaustion~{rows[-1][0]+datetime.timedelta(days=a.remaining/daily)}")
    else: print("no burn recorded")
if __name__=="__main__": main()
