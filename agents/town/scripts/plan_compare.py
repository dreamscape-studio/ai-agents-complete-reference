#!/usr/bin/env python3
"""Compare Town plan snapshots against your measured monthly needs.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


PLANS=[("Free",0,None,0,"weekly briefing"),("Starter",15,1250,2,"daily routines"),("Pro",49,5000,999,"triggers+collaboration"),("Power",99,12000,999,"triggers+collaboration"),("Power Plus",199,40000,999,"triggers+collaboration"),("Team",59,None,999,"pooled credits"),("Team Plus",149,None,999,"pooled credits")]
def main():
    p=argparse.ArgumentParser(description="Find cheapest Town plan snapshot fitting needs (confirm current pricing)")
    p.add_argument("--credits",type=float,default=0,help="credits needed per month")
    p.add_argument("--routines",type=int,default=0,help="custom routines needed")
    p.add_argument("--collaboration",action="store_true",help="need assistant-to-assistant (Pro+)")
    a=p.parse_args()
    for name,price,credits,routines,note in PLANS:
        fits=(credits is None or a.credits<=credits) and a.routines<=routines and (not a.collaboration or routines>2)
        print(f"{name:12} ${price}/mo credits={credits} routines={routines} {note} -> {'FITS' if fits else 'no'}")
    print("snapshot checked 2026-12-25; per-task credit cost NOT VERIFIED as published")


if __name__ == "__main__":
    main()
