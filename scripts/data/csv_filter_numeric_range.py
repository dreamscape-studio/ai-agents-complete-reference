#!/usr/bin/env python3
# csv_filter_numeric_range.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 csv_filter_numeric_range.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Keep CSV rows where a numeric column is within a range.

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
    out = []
    for r in rows:
        try:
            v = float(r.get(a.column, ""))
        except ValueError:
            continue
        if a.min is not None and v < a.min:
            continue
        if a.max is not None and v > a.max:
            continue
        out.append(r)
    return rows_to_csv(out, fields)

def main():
    p = argparse.ArgumentParser(description='Keep CSV rows where a numeric column is within a range.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--column", required=True, help="Numeric column to test")
    p.add_argument("--min", type=float, default=None, help="Minimum value (inclusive)")
    p.add_argument("--max", type=float, default=None, help="Maximum value (inclusive)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    reader = csv.DictReader(io.StringIO(read_input(a)))
    rows = list(reader)
    fields = reader.fieldnames or []
    emit(a, transform(rows, fields, a))

if __name__ == "__main__":
    main()
