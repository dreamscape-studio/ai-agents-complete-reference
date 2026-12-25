#!/usr/bin/env python3
# office_space_per_employee.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 office_space_per_employee.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute office area per employee and capacity.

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
    per=a.area_m2/max(a.employees,1); cap=int(a.area_m2//max(a.target_m2_per_person,1e-9))
    return f"{per:.2f} m2/employee; capacity at {a.target_m2_per_person:g} m2/person={cap}"

def main():
    p = argparse.ArgumentParser(description='Compute office area per employee and capacity.')
    p.add_argument("--area-m2", type=float, default=600, help='Office area m2')
    p.add_argument("--employees", type=int, default=50, help='Employees')
    p.add_argument("--target-m2-per-person", type=float, default=10, help='Target m2 per person')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
