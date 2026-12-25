#!/usr/bin/env python3
# csv_unique_sorted.py
# Source: hseera/python-utilities (unique_and_sorted.py)
# Author: Harinder Seera
# Licence: MIT
# Source URL: https://github.com/hseera/python-utilities/blob/HEAD/unique_and_sorted.py
# Usage: python3 csv_unique_sorted.py FILE.csv COLUMN
# Adaptation: Stdlib csv version printing to stdout; source used a hardcoded path and wrote a file.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse, csv, sys
def main():
    p = argparse.ArgumentParser(description="Print the unique non-empty values of a CSV column, sorted.")
    p.add_argument("file"); p.add_argument("column"); a = p.parse_args()
    with open(a.file, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if rows and a.column not in rows[0]:
        sys.exit("error: no such column: " + a.column)
    for v in sorted({(r.get(a.column) or "").strip() for r in rows} - {""}):
        print(v)
if __name__ == "__main__":
    main()
