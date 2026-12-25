#!/usr/bin/env python3
# csv_dollar_format.py
# Source: hseera/python-utilities (dollar_format.py)
# Author: Harinder Seera
# Licence: MIT
# Source URL: https://github.com/hseera/python-utilities/blob/HEAD/dollar_format.py
# Usage: python3 csv_dollar_format.py FILE.csv COLUMN
# Adaptation: Stdlib version printing formatted values to stdout; source used pandas and a hardcoded path.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse, csv, sys
def main():
    p = argparse.ArgumentParser(description="Print a numeric CSV column formatted as dollars with thousands separators.")
    p.add_argument("file"); p.add_argument("column"); a = p.parse_args()
    with open(a.file, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if rows and a.column not in rows[0]:
        sys.exit("error: no such column: " + a.column)
    for r in rows:
        raw = (r.get(a.column) or "").strip()
        try:
            print("${:,.2f}".format(float(raw)))
        except ValueError:
            print(raw)
if __name__ == "__main__":
    main()
