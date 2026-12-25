#!/usr/bin/env python3
# csv_value_counts.py
# Source: hseera/python-utilities (unique_occurrence_count.py)
# Author: Harinder Seera
# Licence: MIT
# Source URL: https://github.com/hseera/python-utilities/blob/HEAD/unique_occurrence_count.py
# Usage: python3 csv_value_counts.py FILE.csv COLUMN
# Adaptation: Stdlib version of the source unique/occurrence counter; no pandas, stdout only.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse, csv, sys
from collections import Counter
def main():
    p = argparse.ArgumentParser(description="Count occurrences of each value in a CSV column.")
    p.add_argument("file"); p.add_argument("column"); a = p.parse_args()
    with open(a.file, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if rows and a.column not in rows[0]:
        sys.exit("error: no such column: " + a.column)
    counts = Counter((r.get(a.column) or "").strip() for r in rows)
    print("unique values: %d" % len(counts))
    for value, n in counts.most_common():
        print("%s\t%d" % (value, n))
if __name__ == "__main__":
    main()
