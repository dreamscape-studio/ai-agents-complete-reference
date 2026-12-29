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
    if not 1 <= args.months <= 120 or not 1 <= args.seats <= 1000 or (args.budget is not None and args.budget < 0):
        ap.error("--months must be 1..120, --seats 1..1000, --budget >= 0")
    doc = json.load(open(ROOT / "data/api/pricing.json"))
    data = doc["agents"]
    rows = []
    for a in data:
        if a["slug"] == "ollie":  # shut down 2026-11-06, not a live option
            continue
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
    print(f"\nSnapshot checked {doc.get('checked', 'NOT VERIFIED')}. Lowest documented figure only; plans differ. Confirm before paying.")

if __name__ == "__main__":
    main()
