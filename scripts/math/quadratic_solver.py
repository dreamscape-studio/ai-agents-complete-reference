#!/usr/bin/env python3
# quadratic_solver.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 quadratic_solver.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Solve a quadratic equation ax^2 + bx + c = 0.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import cmath, math

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    if a.a == 0:
        raise SystemExit("error: a must not be 0 (not quadratic)")
    disc = a.b * a.b - 4 * a.a * a.c
    if disc >= 0:
        root = math.sqrt(disc)
        return "discriminant: %g\nroots: %g, %g" % (
            disc, (-a.b + root) / (2 * a.a), (-a.b - root) / (2 * a.a))
    root = cmath.sqrt(disc)
    r1, r2 = (-a.b + root) / (2 * a.a), (-a.b - root) / (2 * a.a)
    return "discriminant: %g\ncomplex roots: %s, %s" % (disc, r1, r2)

def main():
    p = argparse.ArgumentParser(description='Solve a quadratic equation ax^2 + bx + c = 0.')
    p.add_argument("a", type=float, help="Coefficient a")
    p.add_argument("b", type=float, help="Coefficient b")
    p.add_argument("c", type=float, help="Coefficient c")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
