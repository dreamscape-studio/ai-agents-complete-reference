#!/usr/bin/env python3
# moving_average_csv_column.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 moving_average_csv_column.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Add a moving-average column for a numeric CSV column.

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
    require_column(fields, a.column)
    name = a.column + "_moving_avg"
    vals = []
    for r in rows:
        try:
            vals.append(float(r.get(a.column, "")))
        except ValueError:
            vals.append(None)
    for i, r in enumerate(rows):
        window = [v for v in vals[max(0, i - a.window + 1):i + 1] if v is not None]
        r[name] = "%.4f" % (sum(window) / len(window)) if window else ""
    return rows_to_csv(rows, fields + [name])

def main():
    p = argparse.ArgumentParser(description='Add a moving-average column for a numeric CSV column.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--column", required=True, help="Numeric column")
    p.add_argument("--window", type=int, default=3, help="Window size (default 3)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    reader = csv.DictReader(io.StringIO(read_input(a)))
    rows = list(reader)
    fields = reader.fieldnames or []
    emit(a, transform(rows, fields, a))

if __name__ == "__main__":
    main()
