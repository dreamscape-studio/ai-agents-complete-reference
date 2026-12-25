#!/usr/bin/env python3
"""Saving from cancelling now versus at renewal.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse, datetime
def main():
    p = argparse.ArgumentParser(description="Compare cancelling a subscription now versus at renewal.")
    p.add_argument("--monthly", type=float, required=True); p.add_argument("--renewal", required=True, help="YYYY-MM-DD")
    p.add_argument("--prepaid-refund", type=float, default=0.0, help="refund if cancelling now")
    p.add_argument("--today", default=datetime.date.today().isoformat()); args = p.parse_args()
    today = datetime.date.fromisoformat(args.today); renewal = datetime.date.fromisoformat(args.renewal)
    months_left = max((renewal - today).days / 30.44, 0)
    print(f"months_until_renewal={months_left:.1f}")
    print(f"cancel_now: refund={args.prepaid_refund:.2f}, avoids {args.monthly*12:.2f}/year after renewal")
    print(f"cancel_at_renewal: keeps {months_left:.1f} months of prepaid use worth about {months_left*args.monthly:.2f}")
    print("hint: cancel now only if the refund beats the value of remaining prepaid use")
if __name__ == "__main__": main()
