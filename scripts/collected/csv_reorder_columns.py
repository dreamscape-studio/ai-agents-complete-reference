#!/usr/bin/env python3
# csv_reorder_columns.py
# Source: hseera/python-utilities (swap_columns.py)
# Author: Harinder Seera
# Licence: MIT
# Source URL: https://github.com/hseera/python-utilities/blob/HEAD/swap_columns.py
# Usage: python3 csv_reorder_columns.py FILE.csv COL1 COL2 ...
# Adaptation: Stdlib version printing reordered CSV to stdout; source used pandas, hardcoded columns, and wrote a file.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse, csv, sys
def main():
    p = argparse.ArgumentParser(description="Print a CSV with columns reordered to the given order.")
    p.add_argument("file"); p.add_argument("columns", nargs="+"); a = p.parse_args()
    with open(a.file, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if rows:
        missing = [c for c in a.columns if c not in rows[0]]
        if missing:
            sys.exit("error: no such column(s): " + ", ".join(missing))
    w = csv.DictWriter(sys.stdout, fieldnames=a.columns, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow(r)
if __name__ == "__main__":
    main()
