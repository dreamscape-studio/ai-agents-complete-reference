#!/usr/bin/env python3
"""Compute refund/claim deadlines from a purchase date.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse, datetime
def main():
    p = argparse.ArgumentParser(description="Deadline = purchase date + window days; report days remaining.")
    p.add_argument("--purchased", required=True, help="YYYY-MM-DD")
    p.add_argument("--window-days", type=int, required=True)
    p.add_argument("--today", default=datetime.date.today().isoformat())
    args = p.parse_args()
    bought = datetime.date.fromisoformat(args.purchased)
    today = datetime.date.fromisoformat(args.today)
    deadline = bought + datetime.timedelta(days=args.window_days)
    left = (deadline - today).days
    print(f"deadline: {deadline.isoformat()}  days_remaining: {left}  status: {'OPEN' if left >= 0 else 'EXPIRED'}")
if __name__ == "__main__": main()
