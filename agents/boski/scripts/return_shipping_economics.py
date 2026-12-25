#!/usr/bin/env python3
"""Return versus partial refund economics.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse
def main():
    p = argparse.ArgumentParser(description="Net recovery from returning versus accepting a partial refund.")
    p.add_argument("--refund", type=float, required=True); p.add_argument("--return-postage", type=float, required=True)
    p.add_argument("--restocking-fee", type=float, default=0.0); p.add_argument("--partial-offer", type=float, default=None)
    args = p.parse_args()
    net = args.refund - args.return_postage - args.restocking_fee
    print(f"net_return_recovery={net:.2f}")
    if args.partial_offer is not None:
        print(f"partial_offer={args.partial_offer:.2f} better={'partial' if args.partial_offer >= net else 'return'}")
if __name__ == "__main__": main()
