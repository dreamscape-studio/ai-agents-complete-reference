#!/usr/bin/env python3
"""Classify a task into documented Lindy credit bands (estimates, not quotes)."""
import argparse
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tools",type=int,default=1,help="connected tools involved")
    p.add_argument("--documents",type=int,default=0,help="long documents to process")
    p.add_argument("--research",action="store_true",help="deep research involved")
    p.add_argument("--build",action="store_true",help="large build/project")
    p.add_argument("--phone-minutes",type=float,default=0)
    a=p.parse_args()
    if a.build: band="large build: 1,000-2,500 credits (documented estimate)"
    elif a.research or a.documents>=3 or a.tools>=4: band="deeper work: 250-1,000 credits (documented estimate)"
    else: band="everyday ask: 2-250 credits (documented estimate)"
    print(band)
    if a.phone_minutes: print(f"phone: from {25*a.phone_minutes:.0f} credits at documented from-25/minute, plus number rental")
    print("Measure actuals in Billing/usage; bands are estimates.")
    return 0
if __name__=="__main__": raise SystemExit(main())
