#!/usr/bin/env python3
# percentile_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 percentile_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute percentiles of numbers in a text file (linear interpolation).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import math, re

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def read_input(args):
    if getattr(args, "input", None) and args.input != "-":
        return Path(args.input).read_text(encoding="utf-8-sig", errors="replace")
    return sys.stdin.read()

def transform(text, a):
    vals = sorted(float(x) for x in re.findall(r"[+-]?\d+(?:\.\d+)?", text))
    if not vals:
        return "no numbers found"
    out = []
    for raw in a.percentiles.split(","):
        p = float(raw)
        rank = (p / 100.0) * (len(vals) - 1)
        lo, hi = math.floor(rank), math.ceil(rank)
        value = vals[lo] if lo == hi else vals[lo] + (vals[hi] - vals[lo]) * (rank - lo)
        out.append("p%s: %.4f" % (raw.strip(), value))
    return "\n".join(out)

def main():
    p = argparse.ArgumentParser(description='Compute percentiles of numbers in a text file (linear interpolation).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--percentiles", default="50,90,95,99", help="Comma-separated percentiles")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
