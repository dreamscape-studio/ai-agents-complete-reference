#!/usr/bin/env python3
# golf_putts_per_round_stats.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 golf_putts_per_round_stats.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Analyse putting: putts per hole and per green in regulation.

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
    return f"putts/hole={a.putts/max(a.holes,1):.2f}; putts/GIR={a.putts_on_gir/max(a.greens_in_regulation,1):.2f}"

def main():
    p = argparse.ArgumentParser(description='Analyse putting: putts per hole and per green in regulation.')
    p.add_argument("--putts", type=int, default=32, help='Total putts')
    p.add_argument("--holes", type=int, default=18, help='Holes played')
    p.add_argument("--greens-in-regulation", type=int, default=9, help='Greens in regulation')
    p.add_argument("--putts-on-gir", type=int, default=17, help='Putts on GIR holes')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
