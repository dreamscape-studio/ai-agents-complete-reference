#!/usr/bin/env python3
"""Judge a current price against price history (CSV).

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse, csv, statistics
def main():
    p = argparse.ArgumentParser(description="Price history CSV columns date,price; judge the current price.")
    p.add_argument("csv_file"); p.add_argument("--current", type=float, required=True); args = p.parse_args()
    prices = []
    with open(args.csv_file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f): prices.append(float(row["price"]))
    if not prices: raise SystemExit("no prices in file")
    low, med, high = min(prices), statistics.median(prices), max(prices)
    verdict = "at/below historic low" if args.current <= low else ("below median" if args.current < med else "not a bargain")
    print(f"observations={len(prices)} low={low:.2f} median={med:.2f} high={high:.2f} current={args.current:.2f} verdict={verdict}")
if __name__ == "__main__": main()
