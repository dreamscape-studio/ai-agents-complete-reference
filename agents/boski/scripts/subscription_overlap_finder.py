#!/usr/bin/env python3
"""Find duplicate-category subscriptions in a CSV.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse, csv, collections
def main():
    p = argparse.ArgumentParser(description="Find overlapping subscriptions. CSV columns: name,category,monthly_cost")
    p.add_argument("csv_file"); args = p.parse_args()
    groups = collections.defaultdict(list)
    with open(args.csv_file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            groups[row["category"].strip().lower()].append((row["name"], float(row["monthly_cost"])))
    found = False
    for cat, items in sorted(groups.items()):
        if len(items) > 1:
            found = True; items.sort(key=lambda x: x[1])
            saving = sum(c for _, c in items[:-1]) * 12
            print(f"{cat}: {items} -> keeping the priciest, dropping the rest saves {saving:.2f}/year")
    if not found: print("no overlapping categories found")
if __name__ == "__main__": main()
