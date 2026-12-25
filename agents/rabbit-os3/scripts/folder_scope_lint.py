#!/usr/bin/env python3
"""Lint a task brief for machine, folder, approval gate and backup mentions.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, sys
CHECKS={"machine named":("machine","computer","laptop","desktop"),"folder scoped":("folder","directory","path"),"approval gate":("approve","approval","ask me","wait for"),"backup/undo":("backup","undo","copy","snapshot"),"evidence":("evidence","confirmation","receipt","screenshot")}
def main():
    p=argparse.ArgumentParser(description="Lint a rabbit OS3 task brief"); p.add_argument("brief"); a=p.parse_args()
    t=open(a.brief,encoding="utf-8").read().lower(); missing=[k for k,v in CHECKS.items() if not any(x in t for x in v)]
    for k in CHECKS: print(("OK  " if k not in missing else "MISS"),k)
    return 1 if missing else 0
if __name__=="__main__": sys.exit(main())
