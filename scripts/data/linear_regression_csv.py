#!/usr/bin/env python3
# linear_regression_csv.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 linear_regression_csv.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Least-squares linear regression y = m*x + b for two CSV columns.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def read_input(args):
    if getattr(args, "input", None) and args.input != "-":
        return Path(args.input).read_text(encoding="utf-8-sig", errors="replace")
    return sys.stdin.read()

import csv, io
def rows_to_csv(rows, fields, delimiter=","):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=fields, delimiter=delimiter, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k, "") for k in fields})
    return buf.getvalue()
def require_column(fields, name):
    if name not in fields:
        raise SystemExit("error: column not found: %r (have: %s)" % (name, ", ".join(fields)))

def transform(rows, fields, a):
    require_column(fields, a.x); require_column(fields, a.y)
    pts = []
    for r in rows:
        try:
            pts.append((float(r[a.x]), float(r[a.y])))
        except ValueError:
            pass
    if len(pts) < 2:
        return "not enough numeric pairs"
    mx = sum(p[0] for p in pts) / len(pts)
    my = sum(p[1] for p in pts) / len(pts)
    den = sum((x - mx) ** 2 for x, y in pts)
    slope = sum((x - mx) * (y - my) for x, y in pts) / den if den else 0.0
    intercept = my - slope * mx
    return "pairs: %d\nslope: %.6f\nintercept: %.6f\nequation: y = %.6f*x + %.6f" % (
        len(pts), slope, intercept, slope, intercept)

def main():
    p = argparse.ArgumentParser(description='Least-squares linear regression y = m*x + b for two CSV columns.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--x", required=True, help="Independent numeric column")
    p.add_argument("--y", required=True, help="Dependent numeric column")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    reader = csv.DictReader(io.StringIO(read_input(a)))
    rows = list(reader)
    fields = reader.fieldnames or []
    emit(a, transform(rows, fields, a))

if __name__ == "__main__":
    main()
