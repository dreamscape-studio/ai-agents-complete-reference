#!/usr/bin/env python3
# camera_exposure_ev.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 camera_exposure_ev.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute exposure value from aperture and shutter speed.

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
    ev=math.log2(max(a.aperture,1e-9)**2/max(a.shutter_seconds,1e-12))
    return f"EV (ISO 100) = {ev:.2f} for f/{a.aperture:g} at {a.shutter_seconds:g} s"

def main():
    p = argparse.ArgumentParser(description='Compute exposure value from aperture and shutter speed.')
    p.add_argument("--aperture", type=float, default=2.8, help='F-number')
    p.add_argument("--shutter-seconds", type=float, default=0.008, help='Shutter time seconds (1/125=0.008)')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
