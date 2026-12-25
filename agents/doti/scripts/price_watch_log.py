#!/usr/bin/env python3
"""Analyze a price-watch CSV (date,item,price) for drops toward a target."""
import argparse, csv
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file")
    p.add_argument("--target", type=float, help="alert price")
    a = p.parse_args()
    rows = list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8")))
    prices = [float(r["price"]) for r in rows]
    if not prices:
        print("No rows."); return
    print(f"first ${prices[0]:,.2f}  last ${prices[-1]:,.2f}  low ${min(prices):,.2f}  high ${max(prices):,.2f}")
    if a.target is not None:
        print("Target reached." if min(prices) <= a.target else f"Low is ${min(prices)-a.target:,.2f} above target.")
    print("A watched price is a snapshot, not a hold; confirm at checkout.")
if __name__ == "__main__":
    main()
