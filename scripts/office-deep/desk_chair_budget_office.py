#!/usr/bin/env python3
# desk_chair_budget_office.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 desk_chair_budget_office.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Budget desks and chairs for a team with spares.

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
    sets=math.ceil(a.people*(1+a.spare_percent/100)); total=sets*(a.desk_cost+a.chair_cost)
    return f"sets needed={sets}; total approx {total:.2f}"

def main():
    p = argparse.ArgumentParser(description='Budget desks and chairs for a team with spares.')
    p.add_argument("--people", type=int, default=25, help='People')
    p.add_argument("--desk-cost", type=float, default=250, help='Desk cost')
    p.add_argument("--chair-cost", type=float, default=180, help='Chair cost')
    p.add_argument("--spare-percent", type=float, default=10, help='Spare percent')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
