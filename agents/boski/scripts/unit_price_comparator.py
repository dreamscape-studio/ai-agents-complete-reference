#!/usr/bin/env python3
"""Compare pack sizes by price per unit.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse
def main():
    p = argparse.ArgumentParser(description="Compare packs by unit price. Example: --pack 750g:6.00 --pack 1kg:7.50 --per 100")
    p.add_argument("--pack", action="append", required=True, help="quantity:price, quantity in the same unit")
    p.add_argument("--per", type=float, default=100, help="report price per this many units")
    args = p.parse_args()
    rows = []
    for spec in args.pack:
        qty, price = spec.rsplit(":", 1)
        qty = float(qty.rstrip("gmlkK")); price = float(price)
        if qty <= 0: raise SystemExit(f"quantity must be positive: {spec}")
        rows.append((price / qty * args.per, qty, price))
    for unit, qty, price in sorted(rows):
        print(f"qty={qty:g} price={price:.2f} per_{args.per:g}={unit:.4f}")
    best = min(rows); print(f"cheapest per unit: qty={best[1]:g} at {best[0]:.4f} per {args.per:g}")
if __name__ == "__main__": main()
