#!/usr/bin/env python3
"""Orders needed for a membership to pay off.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse, math
def main():
    p = argparse.ArgumentParser(description="Break-even orders for a paid membership or delivery pass.")
    p.add_argument("--fee", type=float, required=True, help="membership fee for the period")
    p.add_argument("--saving-per-order", type=float, required=True)
    p.add_argument("--orders", type=int, default=None, help="your expected orders in the period")
    args = p.parse_args()
    if args.saving_per_order <= 0: raise SystemExit("saving per order must be positive")
    need = math.ceil(args.fee / args.saving_per_order)
    print(f"break_even_orders={need}")
    if args.orders is not None:
        net = args.orders * args.saving_per_order - args.fee
        print(f"at {args.orders} orders net={net:.2f} verdict={'worth it' if net > 0 else 'not worth it'}")
if __name__ == "__main__": main()
