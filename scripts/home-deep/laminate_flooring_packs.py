#!/usr/bin/env python3
# laminate_flooring_packs.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 laminate_flooring_packs.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate laminate packs needed with waste.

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
    packs=math.ceil(a.area_m2*(1+a.waste_percent/100)/max(a.pack_coverage_m2,1e-9))
    return f"packs needed={packs}"

def main():
    p = argparse.ArgumentParser(description='Estimate laminate packs needed with waste.')
    p.add_argument("--area-m2", type=float, default=25, help='Floor area m2')
    p.add_argument("--pack-coverage-m2", type=float, default=2.2, help='Coverage per pack m2')
    p.add_argument("--waste-percent", type=float, default=10, help='Waste percent')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
