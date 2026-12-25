#!/usr/bin/env python3
# electric_power_vi.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 electric_power_vi.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute electrical power and energy use over time.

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
    p=a.voltage*a.current; kwh=p*a.hours/1000
    return f"power={p:.2f} W; energy={kwh:.4f} kWh over {a.hours:g} h"

def main():
    p = argparse.ArgumentParser(description='Compute electrical power and energy use over time.')
    p.add_argument("--voltage", type=float, default=230, help='Voltage V')
    p.add_argument("--current", type=float, default=2, help='Current A')
    p.add_argument("--hours", type=float, default=5, help='Duration hours')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
