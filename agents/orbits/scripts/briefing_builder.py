#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Build a five-line morning briefing from supplied parts."""
import argparse
def main():
    p=argparse.ArgumentParser(description="Build morning briefing")
    p.add_argument("--conflicts",default="none"); p.add_argument("--pickups",default="School 15:30 Alex")
    p.add_argument("--chores",default="trash, laundry"); p.add_argument("--meals",default="tacos")
    p.add_argument("--bills",default="water due tomorrow")
    a=p.parse_args()
    for label,val in [("Conflicts",a.conflicts),("Pickups",a.pickups),("Chores",a.chores),("Meals",a.meals),("Bills/deliveries",a.bills)]:
        print(f"{label}: {val}")
if __name__=="__main__": main()
