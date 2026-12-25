#!/usr/bin/env python3
"""Check whether a time falls inside quiet hours for proactive suggestions.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
from datetime import datetime,time
def parse(s): h,m=map(int,s.split(":")); return time(h,m)
def main():
    p=argparse.ArgumentParser(description="Is now (or --time HH:MM) inside quiet hours?")
    p.add_argument("--start",required=True); p.add_argument("--end",required=True); p.add_argument("--time")
    a=p.parse_args(); now=parse(a.time) if a.time else datetime.now().time()
    s,e=parse(a.start),parse(a.end)
    inside=(s<=now<e) if s<e else (now>=s or now<e)
    print(f"{now.strftime('%H:%M')} is {'INSIDE quiet hours - batch to digest' if inside else 'outside quiet hours'}")
    return 0
if __name__=="__main__": sys.exit(main())
