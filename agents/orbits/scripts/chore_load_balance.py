#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Total chore minutes per member and flag imbalance."""
import argparse, collections
def main():
    p=argparse.ArgumentParser(description="Chore load per member")
    p.add_argument("entries",nargs="*",default=["Alex:60","Sam:45","Alex:30","Jordan:90"])
    a=p.parse_args(); tot=collections.Counter()
    for e in a.entries:
        n,m=e.split(":"); tot[n]+=int(m)
    avg=sum(tot.values())/max(len(tot),1)
    for n in sorted(tot): print(f"{n}: {tot[n]} min ({'above' if tot[n]>avg*1.25 else 'ok'})")
    print(f"Average: {avg:.0f} min")
if __name__=="__main__": main()
