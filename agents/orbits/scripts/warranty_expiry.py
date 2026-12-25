#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Days remaining on warranties from name,YYYY-MM-DD lines."""
import argparse
from datetime import date
def main():
    p=argparse.ArgumentParser(description="Warranty days remaining")
    p.add_argument("--today",default="2026-12-25")
    p.add_argument("items",nargs="*",default=["Washer,2027-03-01","Fridge,2026-12-20"])
    a=p.parse_args(); today=date.fromisoformat(a.today)
    for it in a.items:
        n,d=it.split(","); days=(date.fromisoformat(d)-today).days
        print(f"{n}: {days} days ({'EXPIRED' if days<0 else 'ok'})")
if __name__=="__main__": main()
