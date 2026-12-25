#!/usr/bin/env python3
# Shopping list prioritizer - Fit a shopping list to a budget by priority.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Prioritise a shopping list against a budget before delegating the order.")
    p.add_argument("--item", action="append", required=True, metavar="NAME:PRIORITY:PRICE",
                   help="Repeat per item; higher priority number matters more")
    p.add_argument("--budget", type=float, required=True, help="Total budget including delivery")
    p.add_argument("--delivery", type=float, default=0, help="Delivery and fees")
    a = p.parse_args()
    rows = []
    for raw in a.item:
        name, pri, price = raw.rsplit(":", 2)
        rows.append((name, int(pri), float(price)))
    rows.sort(key=lambda r: -r[1])
    remaining = a.budget - a.delivery
    chosen, dropped = [], []
    for name, pri, price in rows:
        if price <= remaining: chosen.append((name, price)); remaining -= price
        else: dropped.append((name, price))
    print("Order these:")
    for name, price in chosen: print(f"  {name:<28} {price:.2f}")
    if dropped:
        print("Drop or defer:")
        for name, price in dropped: print(f"  {name:<28} {price:.2f}")
    print(f"Delivery/fees {a.delivery:.2f}; budget left unspent {remaining:.2f}.")
    print("Approve the exact landed total with Instinct; supported shop catalogue is NOT VERIFIED.")
    return 0
if __name__ == "__main__": sys.exit(main())
