#!/usr/bin/env python3
# inventory_turnover_ratio.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 inventory_turnover_ratio.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute inventory turnover and days of stock.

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
    turn=a.cost_of_goods_sold/max(a.avg_inventory,1e-9)
    return f"inventory turnover={turn:.2f}x/year; days of stock={365/max(turn,1e-9):.1f}"

def main():
    p = argparse.ArgumentParser(description='Compute inventory turnover and days of stock.')
    p.add_argument("--cost-of-goods-sold", type=float, default=600000, help='Annual COGS')
    p.add_argument("--avg-inventory", type=float, default=100000, help='Average inventory value')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
