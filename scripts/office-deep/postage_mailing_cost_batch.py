#!/usr/bin/env python3
# postage_mailing_cost_batch.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 postage_mailing_cost_batch.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute batch mailing cost with weight tiers.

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
    total=a.letters*(a.base_rate+a.extra_per_letter)+a.handling_fee
    return f"total mailing cost={total:.2f} ({total/max(a.letters,1):.3f} per letter)"

def main():
    p = argparse.ArgumentParser(description='Compute batch mailing cost with weight tiers.')
    p.add_argument("--letters", type=int, default=500, help='Letters')
    p.add_argument("--base-rate", type=float, default=0.85, help='Base rate per letter')
    p.add_argument("--extra-per-letter", type=float, default=0.2, help='Extra weight charge per letter')
    p.add_argument("--handling-fee", type=float, default=25, help='Batch handling fee')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
