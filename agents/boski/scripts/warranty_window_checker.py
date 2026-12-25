#!/usr/bin/env python3
"""Check whether a product is inside warranty.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse, datetime
def main():
    p = argparse.ArgumentParser(description="Warranty end = purchase date + months; report cover remaining.")
    p.add_argument("--purchased", required=True); p.add_argument("--months", type=int, required=True)
    p.add_argument("--today", default=datetime.date.today().isoformat()); args = p.parse_args()
    bought = datetime.date.fromisoformat(args.purchased); today = datetime.date.fromisoformat(args.today)
    month = bought.month - 1 + args.months
    end = datetime.date(bought.year + month // 12, month % 12 + 1, min(bought.day, 28))
    print(f"warranty_end={end.isoformat()} covered={today <= end} days_left={(end - today).days}")
if __name__ == "__main__": main()
