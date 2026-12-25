#!/usr/bin/env python3
"""Check a channel map CSV (surface,purpose,approvals,fallback) has a fallback.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, csv, sys
def main():
    p=argparse.ArgumentParser(description="Check a channel map"); p.add_argument("csv_file"); a=p.parse_args()
    rows=list(csv.DictReader(open(a.csv_file,encoding="utf-8")))
    problems=[r["surface"] for r in rows if not (r.get("fallback") or "").strip()]
    print(f"{len(rows)} surfaces; missing fallback: {', '.join(problems) if problems else 'none'}")
    return 1 if problems else 0
if __name__=="__main__": sys.exit(main())
