#!/usr/bin/env python3
# hydration_sweat_loss_sport.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 hydration_sweat_loss_sport.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate sweat loss and fluid replacement need.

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
    loss=(a.weight_before_kg-a.weight_after_kg)+a.fluid_intake_l
    return f"sweat loss approx {loss:.2f} L ({loss/max(a.hours,1e-9):.2f} L/h); replace about {loss*1.25:.2f} L afterwards"

def main():
    p = argparse.ArgumentParser(description='Estimate sweat loss and fluid replacement need.')
    p.add_argument("--weight-before-kg", type=float, default=75, help='Weight before kg')
    p.add_argument("--weight-after-kg", type=float, default=73.8, help='Weight after kg')
    p.add_argument("--fluid-intake-l", type=float, default=0.5, help='Fluid drunk litres')
    p.add_argument("--hours", type=float, default=1.5, help='Exercise hours')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
