#!/usr/bin/env python3
"""Brute-force cheapest split of a small basket across two sellers.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse, itertools
def main():
    p = argparse.ArgumentParser(description="Items as name:priceA:priceB; shipping per seller, free above a threshold.")
    p.add_argument("--item", action="append", required=True)
    p.add_argument("--shipping-a", type=float, default=0.0); p.add_argument("--shipping-b", type=float, default=0.0)
    p.add_argument("--free-above-a", type=float, default=float("inf")); p.add_argument("--free-above-b", type=float, default=float("inf"))
    args = p.parse_args()
    items = []
    for spec in args.item:
        name, a, b = spec.rsplit(":", 2); items.append((name, float(a), float(b)))
    if len(items) > 20: raise SystemExit("keep baskets to 20 items for brute force")
    best = None
    for mask in range(1 << len(items)):
        sub_a = sum(items[i][1] for i in range(len(items)) if mask >> i & 1)
        sub_b = sum(items[i][2] for i in range(len(items)) if not (mask >> i & 1))
        ship_a = 0 if sub_a == 0 or sub_a >= args.free_above_a else args.shipping_a
        ship_b = 0 if sub_b == 0 or sub_b >= args.free_above_b else args.shipping_b
        total = sub_a + sub_b + ship_a + ship_b
        if best is None or total < best[0]: best = (total, mask, sub_a, sub_b, ship_a, ship_b)
    total, mask, sub_a, sub_b, ship_a, ship_b = best
    print(f"best_total={total:.2f} sellerA_items={sub_a:.2f}+ship{ship_a:.2f} sellerB_items={sub_b:.2f}+ship{ship_b:.2f}")
    print("buy from A:", [items[i][0] for i in range(len(items)) if mask >> i & 1])
    print("buy from B:", [items[i][0] for i in range(len(items)) if not (mask >> i & 1)])
if __name__ == "__main__": main()
