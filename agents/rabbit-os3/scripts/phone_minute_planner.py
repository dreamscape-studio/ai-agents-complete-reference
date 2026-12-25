#!/usr/bin/env python3
"""Plan routine OS3 phone calls inside weekly plan minutes and the 15-minute cap.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, sys
def main():
    p=argparse.ArgumentParser(description="Plan phone calls within plan minutes")
    p.add_argument("--plan-minutes",type=float,required=True); p.add_argument("--reserve",type=float,default=10); p.add_argument("--average-call",type=float,default=5); a=p.parse_args()
    if a.average_call>15: print("average call exceeds the 15-minute per-call cap"); return 2
    usable=max(0.0,a.plan_minutes-a.reserve); calls=int(usable//a.average_call)
    print(f"usable {usable:.0f} min after reserve; {calls} routine call(s) at {a.average_call:.0f} min average")
    return 0
if __name__=="__main__": sys.exit(main())
