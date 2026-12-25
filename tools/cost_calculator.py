#!/usr/bin/env python3
"""Estimate yearly agent cost from the dated pricing snapshot.

Uses the lowest documented monthly figure per agent in data/api/pricing.json.
Agents with no documented monthly price are listed as NOT VERIFIED, never
guessed. The site has the same calculator interactively.

Usage: python3 tools/cost_calculator.py [--months 12] [--seats 1] [--budget 20]
"""
import argparse, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--months", type=int, default=12)
    ap.add_argument("--seats", type=int, default=1)
    ap.add_argument("--budget", type=float, help="monthly budget per seat in USD")
    args = ap.parse_args()
    data = json.load(open(ROOT / "data/api/pricing.json"))["agents"]
    rows = []
    for a in data:
        monthly = a["lowest_documented_monthly_usd"]
        if monthly is None:
            rows.append((float("inf"), a["name"], "NOT VERIFIED — no documented monthly price"))
        else:
            total = monthly * args.months * args.seats
            flag = ""
            if args.budget is not None:
                flag = " within budget" if monthly <= args.budget else " OVER budget"
            rows.append((total, a["name"], f"${monthly:.2f}/month/seat -> ${total:.2f} for {args.months} months x {args.seats} seat(s){flag}"))
    for _, name, line in sorted(rows):
        print(f"{name}: {line}")
    print("\nSnapshot checked 2026-12-25. Lowest documented figure only; plans differ. Confirm before paying.")

if __name__ == "__main__":
    main()
