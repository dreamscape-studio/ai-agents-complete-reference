#!/usr/bin/env python3
# purchase_order_total_tax.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 purchase_order_total_tax.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute purchase order total with tax and shipping.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
All arguments have demo defaults, so running with no arguments works.
"""
import argparse, math, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    sub=a.unit_price*a.quantity; tax=sub*a.tax_percent/100
    return f"subtotal={sub:.2f}; tax={tax:.2f}; shipping={a.shipping:.2f}; total={sub+tax+a.shipping:.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute purchase order total with tax and shipping.')
    p.add_argument("--unit-price", type=float, default=25, help='Unit price')
    p.add_argument("--quantity", type=int, default=40, help='Quantity')
    p.add_argument("--tax-percent", type=float, default=14, help='Tax percent')
    p.add_argument("--shipping", type=float, default=60, help='Shipping cost')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
