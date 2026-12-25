#!/usr/bin/env python3
# volleyball_attack_efficiency.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 volleyball_attack_efficiency.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute volleyball hitting efficiency.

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
    eff=(a.kills-a.errors)/max(a.attempts,1)
    return f"hitting efficiency={eff:.3f} ({eff*100:.1f}%)"

def main():
    p = argparse.ArgumentParser(description='Compute volleyball hitting efficiency.')
    p.add_argument("--kills", type=int, default=18, help='Kills')
    p.add_argument("--errors", type=int, default=5, help='Attack errors')
    p.add_argument("--attempts", type=int, default=42, help='Attack attempts')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
