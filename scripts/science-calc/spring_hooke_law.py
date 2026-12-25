#!/usr/bin/env python3
# spring_hooke_law.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 spring_hooke_law.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Apply Hooke's law and spring potential energy.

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
    f=a.spring_constant*a.extension_m; e=0.5*a.spring_constant*a.extension_m**2
    return f"force={f:.4f} N; stored energy={e:.4f} J"

def main():
    p = argparse.ArgumentParser(description="Apply Hooke's law and spring potential energy.")
    p.add_argument("--spring-constant", type=float, default=200, help='k in N/m')
    p.add_argument("--extension-m", type=float, default=0.1, help='Extension in metres')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
