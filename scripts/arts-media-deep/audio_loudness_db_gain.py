#!/usr/bin/env python3
# audio_loudness_db_gain.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 audio_loudness_db_gain.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert decibel gain to amplitude and power multipliers.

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
    amp=10**(a.gain_db/20); power=10**(a.gain_db/10)
    return f"{a.gain_db:g} dB -> amplitude x{amp:.4f}; power x{power:.4f}"

def main():
    p = argparse.ArgumentParser(description='Convert decibel gain to amplitude and power multipliers.')
    p.add_argument("--gain-db", type=float, default=6, help='Gain in decibels')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
