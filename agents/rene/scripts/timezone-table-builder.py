#!/usr/bin/env python3
"""Build a two-zone time table for given local times (fixed offsets, labelled).

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse
p=argparse.ArgumentParser(description="Convert HH:MM times between fixed UTC offsets")
p.add_argument("times",nargs="+",help="HH:MM times")
p.add_argument("--from-offset",type=float,required=True,help="e.g. 1 for UTC+1")
p.add_argument("--to-offset",type=float,required=True)
a=p.parse_args(); diff=int((a.to_offset-a.from_offset)*60)
for t in a.times:
    h,mi=map(int,t.split(":")); total=(h*60+mi+diff)%(24*60)
    print(f"{t} (UTC{a.from_offset:+g}) = {total//60:02d}:{total%60:02d} (UTC{a.to_offset:+g})")
print("Fixed offsets only; check daylight-saving rules for real travel.")
