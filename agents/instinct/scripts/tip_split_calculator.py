#!/usr/bin/env python3
# Tip and split calculator - Split a restaurant bill with tip across the party.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Split a dining bill with tip; useful after a delegated group booking.")
    p.add_argument("--total", type=float, required=True, help="Bill total before tip")
    p.add_argument("--people", type=int, default=2, help="Number sharing")
    p.add_argument("--tip-percent", type=float, default=10, help="Tip percentage")
    a = p.parse_args()
    if a.people < 1: print("People must be at least 1.", file=sys.stderr); return 2
    tip = a.total * a.tip_percent / 100
    grand = a.total + tip
    print(f"Bill {a.total:.2f} + tip {tip:.2f} ({a.tip_percent:g}%) = {grand:.2f}")
    print(f"Per person ({a.people}): {grand/a.people:.2f}")
    return 0
if __name__ == "__main__": sys.exit(main())
