#!/usr/bin/env python3
# lens_field_of_view.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 lens_field_of_view.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute horizontal field of view from focal length and sensor width.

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
    fov=2*math.degrees(math.atan((a.sensor_width_mm/2)/max(a.focal_mm,1e-9)))
    return f"horizontal FOV={fov:.2f} degrees"

def main():
    p = argparse.ArgumentParser(description='Compute horizontal field of view from focal length and sensor width.')
    p.add_argument("--focal-mm", type=float, default=50, help='Focal length mm')
    p.add_argument("--sensor-width-mm", type=float, default=36, help='Sensor width mm')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
