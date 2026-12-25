#!/usr/bin/env python3
"""Check an r1 program spec names one job, inputs, external actions and exit path.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, sys
FIELDS=["job","button","voice","external action","exit","failure"]
def main():
    p=argparse.ArgumentParser(description="Check an r1 program specification"); p.add_argument("file"); a=p.parse_args()
    t=open(a.file,encoding="utf-8").read().lower(); missing=[f for f in FIELDS if f not in t]
    print("missing fields:",", ".join(missing) if missing else "none")
    return 1 if missing else 0
if __name__=="__main__": sys.exit(main())
