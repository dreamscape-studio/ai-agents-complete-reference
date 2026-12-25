#!/usr/bin/env python3
# electricity_cost_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 electricity_cost_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Electricity cost from watts, hours of use and price per kWh.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    kwh = a.watts / 1000 * a.hours
    return "energy: %.3f kWh\ncost: %.2f" % (kwh, kwh * a.price_per_kwh)

def main():
    p = argparse.ArgumentParser(description='Electricity cost from watts, hours of use and price per kWh.')
    p.add_argument("--watts", type=float, required=True, help="Device power in watts")
    p.add_argument("--hours", type=float, required=True, help="Hours of use")
    p.add_argument("--price-per-kwh", type=float, required=True, help="Price per kWh")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
