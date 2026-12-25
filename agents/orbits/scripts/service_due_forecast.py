#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Forecast maintenance due dates from last service plus interval days."""
import argparse
from datetime import date,timedelta
def main():
    p=argparse.ArgumentParser(description="Maintenance due forecast")
    p.add_argument("items",nargs="*",default=["HVAC filter,2026-10-01,90","Car service,2026-06-15,180"])
    a=p.parse_args()
    for it in a.items:
        n,d,iv=it.split(","); due=date.fromisoformat(d)+timedelta(days=int(iv)); print(f"{n}: due {due}")
if __name__=="__main__": main()
