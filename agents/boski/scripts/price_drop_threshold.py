#!/usr/bin/env python3
"""Decide whether a price drop is worth an alert.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse
def main():
    p = argparse.ArgumentParser(description="Alert only on a meaningful drop below target delivered price.")
    p.add_argument("--current", type=float, required=True); p.add_argument("--target", type=float, required=True)
    p.add_argument("--previous", type=float, default=None)
    p.add_argument("--min-drop-percent", type=float, default=5.0)
    args = p.parse_args()
    below = args.current <= args.target
    drop = None
    if args.previous: drop = (args.previous - args.current) / args.previous * 100
    meaningful = drop is None or drop >= args.min_drop_percent
    print(f"below_target={below} drop_percent={None if drop is None else round(drop,2)} alert={below and meaningful}")
if __name__ == "__main__": main()
