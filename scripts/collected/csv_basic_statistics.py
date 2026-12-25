#!/usr/bin/env python3
# csv_basic_statistics.py
# Source: hseera/python-utilities (basic_statistics.py)
# Author: Harinder Seera
# Licence: MIT
# Source URL: https://github.com/hseera/python-utilities/blob/HEAD/basic_statistics.py
# Usage: python3 csv_basic_statistics.py FILE.csv COLUMN
# Adaptation: Stdlib statistics version of the source pandas describe(); stdout only.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse, csv, statistics, sys
def main():
    p = argparse.ArgumentParser(description="Basic statistics for a numeric CSV column.")
    p.add_argument("file"); p.add_argument("column"); a = p.parse_args()
    with open(a.file, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if rows and a.column not in rows[0]:
        sys.exit("error: no such column: " + a.column)
    vals, skipped = [], 0
    for r in rows:
        try:
            vals.append(float(r.get(a.column)))
        except (TypeError, ValueError):
            skipped += 1
    if not vals:
        sys.exit("error: no numeric values in column")
    vals.sort()
    def pct(q):
        return vals[min(len(vals)-1, int(q * len(vals)))]
    print("count: %d (skipped non-numeric: %d)" % (len(vals), skipped))
    print("min: %g" % vals[0]); print("p25: %g" % pct(0.25))
    print("median: %g" % statistics.median(vals)); print("p75: %g" % pct(0.75))
    print("p90: %g" % pct(0.90)); print("p95: %g" % pct(0.95))
    print("max: %g" % vals[-1]); print("mean: %g" % statistics.fmean(vals))
if __name__ == "__main__":
    main()
