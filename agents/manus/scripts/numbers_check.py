#!/usr/bin/env python3
# Recompute a percentage or growth rate and compare with the claimed figure.
import argparse
def main():
    p=argparse.ArgumentParser(description="Recompute percentage/growth claims from their bases.")
    p.add_argument("--part",type=float,default=46,help="numerator, or new value with --growth")
    p.add_argument("--whole",type=float,default=200,help="denominator, or old value with --growth")
    p.add_argument("--claimed",type=float,default=23.0,help="claimed percent")
    p.add_argument("--growth",action="store_true",help="treat as growth from whole to part")
    p.add_argument("--tolerance",type=float,default=0.5,help="allowed difference in percentage points")
    a=p.parse_args()
    actual=(a.part-a.whole)/a.whole*100 if a.growth else a.part/a.whole*100
    print(f"recomputed: {actual:.2f}%  claimed: {a.claimed:.2f}%  difference: {abs(actual-a.claimed):.2f} points")
    print("CONFIRMED" if abs(actual-a.claimed)<=a.tolerance else "MISMATCH - correct the figure or its base/period")
if __name__=="__main__": main()
