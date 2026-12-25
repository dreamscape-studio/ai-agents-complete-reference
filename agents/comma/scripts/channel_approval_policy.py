#!/usr/bin/env python3
"""Decide which surface may approve an action of a given stakes level.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse
SURFACES={"watch":0,"signal":1,"telegram":1,"imessage":1,"mobile":2,"desktop":3}
def main():
    p=argparse.ArgumentParser(description="Map stakes (0 trivial to 3 irreversible/expensive) to the minimum approval surface.")
    p.add_argument("--stakes",type=int,required=True,choices=[0,1,2,3])
    p.add_argument("--surface",required=True,choices=sorted(SURFACES)); args=p.parse_args()
    ok=SURFACES[args.surface]>=args.stakes
    print(f"decision={'allowed on '+args.surface if ok else 'move to a larger surface; '+args.surface+' is too small for stakes '+str(args.stakes)}")
    print("rule: totals, recipient and terms must be visible on the approving surface, echoed for messaging channels.")
if __name__=="__main__": main()
