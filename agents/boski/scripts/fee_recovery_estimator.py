#!/usr/bin/env python3
"""Expected value of chasing a fee.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse
def main():
    p = argparse.ArgumentParser(description="Expected value of chasing a fee versus your time.")
    p.add_argument("--fee", type=float, required=True)
    p.add_argument("--success-probability", type=float, required=True, help="0 to 1")
    p.add_argument("--minutes", type=float, required=True)
    p.add_argument("--hourly-value", type=float, default=0.0, help="your value of time per hour, 0 to ignore")
    args = p.parse_args()
    if not 0 <= args.success_probability <= 1: raise SystemExit("probability must be 0..1")
    ev = args.fee * args.success_probability - args.minutes / 60 * args.hourly_value
    print(f"expected_value={ev:.2f} verdict={'chase' if ev > 0 else 'write off or batch it'}")
if __name__ == "__main__": main()
