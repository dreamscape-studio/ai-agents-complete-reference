#!/usr/bin/env python3
# revenue_per_employee.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 revenue_per_employee.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute revenue and profit per employee.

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
    return f"revenue/employee={a.revenue/max(a.employees,1):.2f}; profit/employee={a.profit/max(a.employees,1):.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute revenue and profit per employee.')
    p.add_argument("--revenue", type=float, default=5000000, help='Annual revenue')
    p.add_argument("--profit", type=float, default=600000, help='Annual profit')
    p.add_argument("--employees", type=int, default=50, help='Employees')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
