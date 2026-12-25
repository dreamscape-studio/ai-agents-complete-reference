#!/usr/bin/env python3
# refractive_index_snell.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 refractive_index_snell.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Apply Snell's law to find the refraction angle.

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
    s=a.n1*math.sin(math.radians(a.angle_deg))/max(a.n2,1e-12)
    if abs(s)>1: return "total internal reflection: no refracted ray"
    return f"refracted angle={math.degrees(math.asin(s)):.4f} degrees"

def main():
    p = argparse.ArgumentParser(description="Apply Snell's law to find the refraction angle.")
    p.add_argument("--n1", type=float, default=1.0, help='Refractive index medium 1')
    p.add_argument("--n2", type=float, default=1.5, help='Refractive index medium 2')
    p.add_argument("--angle-deg", type=float, default=30, help='Incident angle degrees')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
