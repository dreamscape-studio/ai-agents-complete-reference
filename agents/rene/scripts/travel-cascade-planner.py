#!/usr/bin/env python3
"""Shift anchored plan items by a delay and list what crosses a cutoff.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse
p=argparse.ArgumentParser(description="Cascade a delay through HH:MM plan items")
p.add_argument("--delay-minutes",type=int,required=True)
p.add_argument("--items",required=True,help="Comma list name=HH:MM")
p.add_argument("--cutoff",default="22:00",help="Items ending after this need move/drop decision")
a=p.parse_args()
def m(t): h,mi=map(int,t.split(":")); return h*60+mi
for item in a.items.split(","):
    name,t=item.split("="); new=m(t)+a.delay_minutes
    flag="  <-- crosses cutoff: move/drop/shorten?" if new>m(a.cutoff) else ""
    print(f"{name}: {t} -> {new//60%24:02d}:{new%60:02d}{flag}")
