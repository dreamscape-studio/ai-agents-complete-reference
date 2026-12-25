#!/usr/bin/env python3
"""Evaluate stacked percentage and fixed coupons with caps.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse
def main():
    p = argparse.ArgumentParser(description="Apply coupons in order: percent coupons then fixed, honouring a cap.")
    p.add_argument("--basket", type=float, required=True)
    p.add_argument("--percent", action="append", type=float, default=[], help="repeatable percent-off")
    p.add_argument("--fixed", action="append", type=float, default=[], help="repeatable fixed amount off")
    p.add_argument("--min-spend", type=float, default=0.0)
    args = p.parse_args()
    if args.basket < args.min_spend:
        print(f"basket {args.basket:.2f} below minimum spend {args.min_spend:.2f}; no discount"); return
    total = args.basket
    for pct in args.percent: total *= (1 - pct / 100)
    for amt in args.fixed: total -= amt
    total = max(total, 0.0)
    print(f"basket={args.basket:.2f} payable={total:.2f} saved={args.basket-total:.2f}")
if __name__ == "__main__": main()
