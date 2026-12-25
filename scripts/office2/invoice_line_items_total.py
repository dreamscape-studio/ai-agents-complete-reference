#!/usr/bin/env python3
"""Total invoice line items with per-line tax and a grand total

Usage: python3 invoice_line_items_total.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    rows=[]; subtotal=tax_total=0.0
    for line in a.lines.split(","):
        name,qty,unit,tax=line.split(":"); qty,unit,tax=int(qty),float(unit),float(tax)
        net=qty*unit; tax_amt=net*tax/100; subtotal+=net; tax_total+=tax_amt
        rows.append(f"{name}: {qty} x {unit:.2f} = {net:.2f} + tax {tax_amt:.2f}")
    return "\n".join(rows)+f"\nsubtotal: {subtotal:.2f}\ntax: {tax_total:.2f}\ngrand total: {subtotal+tax_total:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Total invoice line items with per-line tax and a grand total')
    p.add_argument("--lines", type=str, default='Design:2:150:20,Hosting:1:80:20,Support:3:40:0', help='name:qty:unit:tax% per line')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
