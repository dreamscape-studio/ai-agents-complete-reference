#!/usr/bin/env python3
# survey_chain_links_convert.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 survey_chain_links_convert.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert surveyor's chains and links to metres.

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
    total_chains=a.chains+a.links/100; metres=total_chains*20.1168
    return f"{a.chains:g} chains {a.links:g} links = {metres:.4f} m ({metres*3.28084:.3f} ft)"

def main():
    p = argparse.ArgumentParser(description="Convert surveyor's chains and links to metres.")
    p.add_argument("--chains", type=float, default=5, help='Chains (1 chain=20.1168 m)')
    p.add_argument("--links", type=float, default=50, help='Links (100 per chain)')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
