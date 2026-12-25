#!/usr/bin/env python3
"""Total a numeric column in a worksheet CSV, e.g. minutes saved in a value log."""
import argparse, csv
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file")
    p.add_argument("column")
    p.add_argument("--hourly-value", type=float, help="also value the minutes as time")
    a = p.parse_args()
    total, count = 0.0, 0
    for row in csv.DictReader(open(a.csv_file, newline="", encoding="utf-8")):
        try:
            total += float(row[a.column]); count += 1
        except (TypeError, ValueError, KeyError):
            continue
    print(f"{a.column}: total {total:g} over {count} rows, average {total/count:g}" if count else "No numeric rows.")
    if a.hourly_value and count:
        print(f"If these are minutes, value is about ${total/60*a.hourly_value:,.2f}.")
if __name__ == "__main__":
    main()
