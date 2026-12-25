#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Deduplicate a grocery list, summing quantities like 2x milk."""
import argparse, re, collections
def main():
    p=argparse.ArgumentParser(description="Dedupe grocery items with quantities")
    p.add_argument("items",nargs="*",default=["2x milk","milk","3x eggs","bread","2x eggs"])
    a=p.parse_args(); tot=collections.Counter()
    for it in a.items:
        m=re.match(r"(\d+)x\s+(.+)",it.strip(),re.I)
        if m: tot[m.group(2).lower()]+=int(m.group(1))
        else: tot[it.strip().lower()]+=1
    for k in sorted(tot): print(f"{tot[k]}x {k}")
if __name__=="__main__": main()
