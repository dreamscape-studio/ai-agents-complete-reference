#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""List subscription renewals within a window."""
import argparse
from datetime import date
def main():
    p=argparse.ArgumentParser(description="Renewals within window")
    p.add_argument("--today",default="2026-12-25"); p.add_argument("--window",type=int,default=30)
    p.add_argument("subs",nargs="*",default=["Orbits membership,2027-01-10","Music,2026-12-28","Storage,2027-03-01"])
    a=p.parse_args(); today=date.fromisoformat(a.today)
    for s in a.subs:
        n,d=s.split(","); days=(date.fromisoformat(d)-today).days
        if 0<=days<=a.window: print(f"{n}: renews {d} in {days} days")
if __name__=="__main__": main()
