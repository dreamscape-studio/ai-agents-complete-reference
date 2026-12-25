#!/usr/bin/env python3
"""Validate a connected-computer register CSV (nickname,owner,os,scope,revocation,last_audit).

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, csv, sys
def main():
    p=argparse.ArgumentParser(description="Validate a connected-computer register CSV")
    p.add_argument("csv_file"); a=p.parse_args()
    rows=list(csv.DictReader(open(a.csv_file,encoding="utf-8")))
    need={"nickname","owner","os","scope","revocation","last_audit"}
    if not rows or not need.issubset(rows[0]): print("missing columns:",sorted(need-set(rows[0] if rows else []))); return 2
    seen=set(); problems=[]
    for i,r in enumerate(rows,2):
        if r["nickname"] in seen: problems.append(f"line {i}: duplicate nickname {r['nickname']}")
        seen.add(r["nickname"])
        for f in need:
            if not (r.get(f) or "").strip(): problems.append(f"line {i}: empty {f}")
    print(f"{len(rows)} machines, {len(problems)} problems")
    [print(" -",x) for x in problems]
    return 1 if problems else 0
if __name__=="__main__": sys.exit(main())
