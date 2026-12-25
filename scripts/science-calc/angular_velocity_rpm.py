#!/usr/bin/env python3
# angular_velocity_rpm.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 angular_velocity_rpm.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert rpm to angular velocity and tangential speed.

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
    w=a.rpm*2*math.pi/60; v=w*a.radius_m
    return f"omega={w:.4f} rad/s; tangential speed={v:.4f} m/s at r={a.radius_m:g} m"

def main():
    p = argparse.ArgumentParser(description='Convert rpm to angular velocity and tangential speed.')
    p.add_argument("--rpm", type=float, default=3000, help='Revolutions per minute')
    p.add_argument("--radius-m", type=float, default=0.1, help='Radius metres')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
