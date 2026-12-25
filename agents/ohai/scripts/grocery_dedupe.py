#!/usr/bin/env python3
"""Merge grocery lists, sum quantities, drop pantry items. Lines: item or item xN
Example: printf "milk\nmilk x2\neggs\n" | grocery_dedupe.py --pantry eggs
"""
import argparse,re,sys
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--pantry",default=""); a=p.parse_args()
    pantry={x.strip().lower() for x in a.pantry.split(",") if x.strip()}; counts={}
    for line in sys.stdin:
        line=line.strip()
        if not line: continue
        m=re.match(r"(.+?)\s*x\s*(\d+)$",line,re.I)
        name,qty=(m.group(1).strip(),int(m.group(2))) if m else (line,1)
        if name.lower() in pantry: continue
        counts[name]=counts.get(name,0)+qty
    for name in sorted(counts,key=str.lower): print(f"- {name} x{counts[name]}")
if __name__=="__main__": main()
