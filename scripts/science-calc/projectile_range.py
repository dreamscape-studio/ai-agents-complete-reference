#!/usr/bin/env python3
# projectile_range.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 projectile_range.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute projectile range, max height and flight time.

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
    th=math.radians(a.angle_deg); g=max(a.gravity,1e-12)
    rng=a.speed_ms**2*math.sin(2*th)/g; h=(a.speed_ms*math.sin(th))**2/(2*g); t=2*a.speed_ms*math.sin(th)/g
    return f"range={rng:.3f} m; max height={h:.3f} m; flight time={t:.3f} s"

def main():
    p = argparse.ArgumentParser(description='Compute projectile range, max height and flight time.')
    p.add_argument("--speed-ms", type=float, default=30, help='Launch speed m/s')
    p.add_argument("--angle-deg", type=float, default=45, help='Launch angle degrees')
    p.add_argument("--gravity", type=float, default=9.81, help='Gravity m/s^2')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
