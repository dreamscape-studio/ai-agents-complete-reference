#!/usr/bin/env python3
# csv_split_column_values.py
# Source: hseera/python-utilities (split_strings_in_column.py)
# Author: Harinder Seera
# Licence: MIT
# Source URL: https://github.com/hseera/python-utilities/blob/HEAD/split_strings_in_column.py
# Usage: python3 csv_split_column_values.py FILE.csv COLUMN [--sep ', ']
# Adaptation: Stdlib version printing one value per line; source used pandas and wrote a file.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse, csv, sys
def main():
    p = argparse.ArgumentParser(description="Split a delimited CSV column into one value per line.")
    p.add_argument("file"); p.add_argument("column"); p.add_argument("--sep", default=", ")
    a = p.parse_args()
    with open(a.file, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if rows and a.column not in rows[0]:
        sys.exit("error: no such column: " + a.column)
    for r in rows:
        for part in (r.get(a.column) or "").split(a.sep):
            part = part.strip()
            if part:
                print(part)
if __name__ == "__main__":
    main()
