#!/usr/bin/env python3
# Project final spend from credits burned and fraction of work complete.
import argparse
def main():
    p=argparse.ArgumentParser(description="Project final credit spend and compare with the ceiling.")
    p.add_argument("--spent",type=float,default=1600)
    p.add_argument("--ceiling",type=float,default=3000)
    p.add_argument("--fraction-done",type=float,default=0.4,help="0 to 1, judged by stage artefacts, not elapsed time")
    a=p.parse_args()
    if not 0<a.fraction_done<=1: p.error("--fraction-done must be in (0,1]")
    projected=a.spent/a.fraction_done
    print(f"spent {a.spent:.0f} of ceiling {a.ceiling:.0f} ({a.spent/a.ceiling:.0%})")
    print(f"projected final: {projected:.0f} credits")
    if a.spent>=0.8*a.ceiling: print("WARNING: past the 80-percent point - pause and report before continuing.")
    elif projected>a.ceiling: print("WARNING: projection exceeds ceiling - narrow scope or raise ceiling deliberately.")
    else: print("On track against the ceiling.")
if __name__=="__main__": main()
