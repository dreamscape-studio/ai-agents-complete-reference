#!/usr/bin/env python3
# frame_rate_shutter_angle.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 frame_rate_shutter_angle.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert frame rate and shutter angle to shutter speed.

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
    t=(a.angle_deg/360)/max(a.fps,1e-9)
    return f"shutter time={t:.5f} s = 1/{1/max(t,1e-12):.1f} s at {a.fps:g} fps, {a.angle_deg:g} deg"

def main():
    p = argparse.ArgumentParser(description='Convert frame rate and shutter angle to shutter speed.')
    p.add_argument("--fps", type=float, default=24, help='Frames per second')
    p.add_argument("--angle-deg", type=float, default=180, help='Shutter angle degrees')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
