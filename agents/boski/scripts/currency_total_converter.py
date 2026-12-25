#!/usr/bin/env python3
"""Landed cost of a foreign-currency price.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse
def main():
    p = argparse.ArgumentParser(description="Convert a foreign price and add import charges for a landed cost.")
    p.add_argument("--price", type=float, required=True); p.add_argument("--rate", type=float, required=True,
                   help="home currency per 1 foreign unit")
    p.add_argument("--shipping", type=float, default=0.0, help="shipping in foreign currency")
    p.add_argument("--import-percent", type=float, default=0.0, help="taxes/fees as percent of converted goods+shipping")
    p.add_argument("--domestic", type=float, default=None, help="domestic delivered price to compare")
    args = p.parse_args()
    converted = (args.price + args.shipping) * args.rate
    landed = converted * (1 + args.import_percent / 100)
    print(f"converted={converted:.2f} landed={landed:.2f}")
    if args.domestic is not None:
        print(f"domestic={args.domestic:.2f} cheaper={'import' if landed < args.domestic else 'domestic'} by {abs(landed-args.domestic):.2f}")
if __name__ == "__main__": main()
