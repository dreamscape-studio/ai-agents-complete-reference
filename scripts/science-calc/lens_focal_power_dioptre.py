#!/usr/bin/env python3
# lens_focal_power_dioptre.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 lens_focal_power_dioptre.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert lens focal length to optical power in dioptres.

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
    p=100/max(a.focal_length_cm,1e-12)
    return f"f={a.focal_length_cm:g} cm -> power={p:.4f} dioptres"

def main():
    p = argparse.ArgumentParser(description='Convert lens focal length to optical power in dioptres.')
    p.add_argument("--focal-length-cm", type=float, default=25, help='Focal length cm')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
