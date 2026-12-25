#!/usr/bin/env python3
"""Calculate a price-match refund amount.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It difference between paid and current price, with policy window check.
"""
import argparse

import datetime
def run(args):
    diff = round(args.paid - args.now, 2)
    bought = datetime.date.fromisoformat(args.bought)
    age = (datetime.date.fromisoformat(args.today) - bought).days
    print(f"refund difference: {diff} | days since purchase: {age} | "
          f"within {args.window}-day window: {age <= args.window}")
    return 0

def main():
    p = argparse.ArgumentParser(description="Calculate a price-match refund amount. It difference between paid and current price, with policy window check.")
    p.add_argument("--paid", type=float, required=True, help="price paid")
    p.add_argument("--now", type=float, required=True, help="current price")
    p.add_argument("--bought", required=True, help="purchase date")
    p.add_argument("--today", required=True, help="today date")
    p.add_argument("--window", type=int, required=True, help="policy window days")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
