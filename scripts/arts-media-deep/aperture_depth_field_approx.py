#!/usr/bin/env python3
# aperture_depth_field_approx.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 aperture_depth_field_approx.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Approximate depth of field for a lens setup.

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
    f=a.focal_mm/1000; s=a.distance_m; H=f*f/(max(a.aperture,1e-9)*(a.coc_mm/1000))+f
    near=s*(H-f)/max(H+s-2*f,1e-12); far=s*(H-f)/max(H-s,1e-12) if H>s else float("inf")
    return f"hyperfocal={H:.3f} m; near={near:.3f} m; far={far:.3f} m; DOF={far-near:.3f} m"

def main():
    p = argparse.ArgumentParser(description='Approximate depth of field for a lens setup.')
    p.add_argument("--focal-mm", type=float, default=50, help='Focal length mm')
    p.add_argument("--aperture", type=float, default=2.8, help='F-number')
    p.add_argument("--distance-m", type=float, default=3, help='Subject distance m')
    p.add_argument("--coc-mm", type=float, default=0.029, help='Circle of confusion mm')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
