#!/usr/bin/env python3
# cycling_power_speed_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 cycling_power_speed_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate cycling speed from power (simple aero model).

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
    # solve P = 0.5*rho*CdA*v^3 + Crr*m*g*v with typical values
    rho,cda,crr,g=1.225,0.32,0.005,9.81
    v=10.0
    for _ in range(50):
        f=0.5*rho*cda*v**3+crr*a.mass_kg*g*v-a.power_w
        d=1.5*rho*cda*v**2+crr*a.mass_kg*g
        v=max(v-f/max(d,1e-9),0.1)
    return f"estimated speed={v*3.6:.2f} km/h at {a.power_w:g} W (flat, no wind, typical CdA/Crr)"

def main():
    p = argparse.ArgumentParser(description='Estimate cycling speed from power (simple aero model).')
    p.add_argument("--power-w", type=float, default=200, help='Power watts')
    p.add_argument("--mass-kg", type=float, default=80, help='Rider+bike mass kg')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
