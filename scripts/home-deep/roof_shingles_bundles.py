#!/usr/bin/env python3
# roof_shingles_bundles.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 roof_shingles_bundles.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate shingle bundles for a roof area.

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
    bundles=math.ceil(a.roof_area_m2*(1+a.waste_percent/100)/max(a.coverage_per_bundle_m2,1e-9))
    return f"bundles needed approx {bundles}"

def main():
    p = argparse.ArgumentParser(description='Estimate shingle bundles for a roof area.')
    p.add_argument("--roof-area-m2", type=float, default=120, help='Roof area m2')
    p.add_argument("--coverage-per-bundle-m2", type=float, default=3, help='Coverage per bundle m2')
    p.add_argument("--waste-percent", type=float, default=10, help='Waste percent')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
