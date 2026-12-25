#!/usr/bin/env python3
"""Check whether a backup path is newer than a given age in days.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, os, sys, time
def main():
    p=argparse.ArgumentParser(description="Check backup freshness")
    p.add_argument("path"); p.add_argument("--max-days",type=float,default=7); a=p.parse_args()
    if not os.path.exists(a.path): print("backup path does not exist"); return 2
    age=(time.time()-os.path.getmtime(a.path))/86400
    print(f"age {age:.1f} day(s); limit {a.max_days:g}")
    return 0 if age<=a.max_days else 1
if __name__=="__main__": sys.exit(main())
