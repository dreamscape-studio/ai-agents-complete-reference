#!/usr/bin/env python3
# dice_distribution_table.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 dice_distribution_table.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Exact probability distribution for rolling N dice with S sides.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
from collections import Counter

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    if a.dice < 1 or a.sides < 2 or a.dice > 20:
        raise SystemExit("error: dice 1-20, sides at least 2")
    counts = Counter({0: 1})
    for _ in range(a.dice):
        nxt = Counter()
        for total, ways in counts.items():
            for face in range(1, a.sides + 1):
                nxt[total + face] += ways
        counts = nxt
    outcomes = a.sides ** a.dice
    return "\n".join("sum %d: %d ways (%.2f%%)" % (s, c, 100.0 * c / outcomes)
                     for s, c in sorted(counts.items()))

def main():
    p = argparse.ArgumentParser(description='Exact probability distribution for rolling N dice with S sides.')
    p.add_argument("--dice", type=int, default=2, help="Number of dice (default 2)")
    p.add_argument("--sides", type=int, default=6, help="Sides per die (default 6)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
