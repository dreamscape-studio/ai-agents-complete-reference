#!/usr/bin/env python3
# markdown_clearance_price.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 markdown_clearance_price.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Clearance price steps and margin at final markdown.

Usage: python3 markdown_clearance_price.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    price=a.original_price; steps=[]
    for m in [float(x) for x in a.markdowns.split(",")]:
        price*=1-m/100; steps.append(round(price,2))
    return f"price_steps: {steps}\nfinal_price: {price:.2f}\nmargin_at_final: {price-a.cost:.2f}"


def main():
    p = argparse.ArgumentParser(description='Clearance price steps and margin at final markdown')
    p.add_argument("--original-price", type=float, default=80, help='Original price')
    p.add_argument("--cost", type=float, default=34, help='Unit cost')
    p.add_argument("--markdowns", type=str, default='20,30,50', help='Successive markdown percents')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
