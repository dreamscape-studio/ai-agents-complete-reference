#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Sort bills by due date and total the amount due."""
import argparse
from datetime import date
def main():
    p=argparse.ArgumentParser(description="Sort bills by due date")
    p.add_argument("bills",nargs="*",default=["Electric,2026-12-28,84.50","Water,2026-12-27,32.00","Internet,2027-01-03,55.00"])
    a=p.parse_args(); rows=[]
    for b in a.bills:
        n,d,amt=b.split(","); rows.append((date.fromisoformat(d),n,float(amt)))
    total=0
    for d,n,amt in sorted(rows): print(f"{d} {n}: {amt:.2f}"); total+=amt
    print(f"Total due: {total:.2f}")
if __name__=="__main__": main()
