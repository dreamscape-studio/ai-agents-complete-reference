#!/usr/bin/env python3
"""List trials ending within N days from a CSV.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse, csv, datetime
def main():
    p = argparse.ArgumentParser(description="Trials ending soon. CSV columns: service,conversion_date,conversion_price")
    p.add_argument("csv_file"); p.add_argument("--within-days", type=int, default=7)
    p.add_argument("--today", default=datetime.date.today().isoformat()); args = p.parse_args()
    today = datetime.date.fromisoformat(args.today); at_risk = 0.0
    with open(args.csv_file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            end = datetime.date.fromisoformat(row["conversion_date"]); left = (end - today).days
            if 0 <= left <= args.within_days:
                at_risk += float(row["conversion_price"])
                print(f"{row['service']}: converts {end} in {left}d at {row['conversion_price']}")
    print(f"total_at_risk={at_risk:.2f}")
if __name__ == "__main__": main()
