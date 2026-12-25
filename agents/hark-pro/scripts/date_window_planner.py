#!/usr/bin/env python3
"""List candidate dates in a flexible travel window with weekdays.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
from datetime import date,timedelta
def main():
    p=argparse.ArgumentParser(description="List dates in a window, marking weekends")
    p.add_argument("--start",required=True); p.add_argument("--end",required=True)
    p.add_argument("--nights",type=int,default=2); a=p.parse_args()
    s=date.fromisoformat(a.start); e=date.fromisoformat(a.end); d=s
    while d<=e:
        print(f"{d.isoformat()} {d.strftime('%A')} -> return {(d+timedelta(days=a.nights)).isoformat()}")
        d+=timedelta(days=1)
    return 0
if __name__=="__main__": sys.exit(main())
