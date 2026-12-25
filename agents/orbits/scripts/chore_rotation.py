#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Build a fair chore rotation across household members."""
import argparse, itertools
def main():
    p=argparse.ArgumentParser(description="Rotate chores across members for N weeks")
    p.add_argument("--chores",default="kitchen,bathroom,laundry,trash")
    p.add_argument("--members",default="Alex,Sam,Jordan")
    p.add_argument("--weeks",type=int,default=4)
    a=p.parse_args(); chores=a.chores.split(","); members=a.members.split(",")
    for wk in range(a.weeks):
        print(f"Week {wk+1}:", ", ".join(f"{c}={members[(i+wk)%len(members)]}" for i,c in enumerate(chores)))
if __name__=="__main__": main()
