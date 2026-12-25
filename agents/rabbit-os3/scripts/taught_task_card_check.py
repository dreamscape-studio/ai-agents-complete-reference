#!/usr/bin/env python3
"""Check a taught-task card has example, rule, exceptions, must-nots and checkpoints.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, sys
FIELDS=["example","rule","exception","must-not","checkpoint","machine"]
def main():
    p=argparse.ArgumentParser(description="Check a taught-task card"); p.add_argument("file"); a=p.parse_args()
    t=open(a.file,encoding="utf-8").read().lower(); missing=[f for f in FIELDS if f not in t]
    print("missing fields:",", ".join(missing) if missing else "none")
    return 1 if missing else 0
if __name__=="__main__": sys.exit(main())
