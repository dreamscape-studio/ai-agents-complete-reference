#!/usr/bin/env python3
"""Check whether a HH:MM time falls inside quiet hours (may wrap midnight).

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse
p=argparse.ArgumentParser(description="Is a time inside quiet hours?")
p.add_argument("--time",required=True); p.add_argument("--start",default="22:00"); p.add_argument("--end",default="07:00")
a=p.parse_args()
def m(t): h,mi=map(int,t.split(":")); return h*60+mi
t,s,e=m(a.time),m(a.start),m(a.end)
inside=(s<=t<e) if s<e else (t>=s or t<e)
print("QUIET: batch unless truly urgent" if inside else "OK to alert")
