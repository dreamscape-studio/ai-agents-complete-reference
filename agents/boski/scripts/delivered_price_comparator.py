#!/usr/bin/env python3
"""Rank sellers by total delivered price.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse
def main():
    p = argparse.ArgumentParser(description="Rank offers by delivered price: item+shipping+tax+fees-discount.")
    p.add_argument("--offer", action="append", required=True,
                   help="name:item:shipping:tax:fees:discount (trailing fields optional)")
    args = p.parse_args(); rows = []
    for spec in args.offer:
        parts = spec.split(":"); name = parts[0]
        nums = [float(x) for x in parts[1:]] + [0.0] * 5
        item, ship, tax, fees, disc = nums[:5]
        rows.append((item + ship + tax + fees - disc, name, item, ship))
    for total, name, item, ship in sorted(rows):
        print(f"{name}: delivered={total:.2f} (item={item:.2f} shipping={ship:.2f})")
    print("winner:", min(rows)[1], f"{min(rows)[0]:.2f}")
if __name__ == "__main__": main()
