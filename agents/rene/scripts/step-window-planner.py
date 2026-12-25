#!/usr/bin/env python3
"""Split a general activity goal into walking windows between meetings (general info).

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse
p=argparse.ArgumentParser(description="Suggest walking-window lengths from available gaps")
p.add_argument("--gaps",required=True,help="Comma-separated gap minutes, e.g. 15,30,10")
p.add_argument("--buffer",type=int,default=5,help="Minutes kept free in each gap")
a=p.parse_args()
for g in [int(x) for x in a.gaps.split(",") if x.strip()]:
    usable=max(0,g-a.buffer)
    print(f"Gap {g} min -> optional walk up to {usable} min" if usable>=5 else f"Gap {g} min -> too short, keep as buffer")
print("General scheduling information only; not medical advice or a step prescription.")
