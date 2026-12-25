#!/usr/bin/env python3
"""Build a school lunch rotation avoiding banned and uneaten items.
Example: lunchbox_rotation.py --mains sandwich,pasta,wrap,rice,soup --banned nuts --uneaten soup
"""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mains",required=True); p.add_argument("--fruits",default="apple,banana,berries,orange,grapes")
    p.add_argument("--snacks",default="crackers,yogurt,cheese,popcorn,muffin")
    p.add_argument("--banned",default=""); p.add_argument("--uneaten",default=""); p.add_argument("--days",type=int,default=5); a=p.parse_args()
    bad={x.strip().lower() for x in (a.banned+","+a.uneaten).split(",") if x.strip()}
    def clean(s): return [x.strip() for x in s.split(",") if x.strip() and x.strip().lower() not in bad]
    mains,fruits,snacks=clean(a.mains),clean(a.fruits),clean(a.snacks)
    if not mains or not fruits or not snacks: sys.exit("not enough allowed items after removing banned/uneaten")
    for d in range(a.days):
        print(f"Day {d+1}: {mains[d%len(mains)]} + {fruits[d%len(fruits)]} + {snacks[d%len(snacks)]} + water")
if __name__=="__main__": main()
