#!/usr/bin/env python3
# soccer_expected_goals_simple.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 soccer_expected_goals_simple.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Simple expected-goals estimate from shots and shot quality.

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
    xg=a.big_chances*0.38+max(a.on_target-a.big_chances,0)*0.12+max(a.shots-a.on_target,0)*0.03
    return f"rough xG approx {xg:.2f} from {a.shots} shots (toy model, not a provider model)"

def main():
    p = argparse.ArgumentParser(description='Simple expected-goals estimate from shots and shot quality.')
    p.add_argument("--shots", type=int, default=15, help='Shots taken')
    p.add_argument("--on-target", type=int, default=6, help='Shots on target')
    p.add_argument("--big-chances", type=int, default=3, help='Big chances')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
