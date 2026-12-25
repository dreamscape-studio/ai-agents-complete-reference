#!/usr/bin/env python3
# csv_numeric_column_stats.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 csv_numeric_column_stats.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Statistics for one numeric CSV column (count, sum, mean, median, min, max, stdev).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import statistics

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
    vals = []
    for r in rows:
        try:
            vals.append(float(r.get(a.column, "")))
        except ValueError:
            pass
    if not vals:
        return "no numeric values in column %s" % a.column
    lines = [("count", len(vals)), ("sum", "%.4f" % sum(vals)),
             ("mean", "%.4f" % statistics.fmean(vals)),
             ("median", "%.4f" % statistics.median(vals)),
             ("min", "%.4f" % min(vals)), ("max", "%.4f" % max(vals)),
             ("stdev", "%.4f" % (statistics.pstdev(vals) if len(vals) > 1 else 0))]
    return "\n".join("%s: %s" % kv for kv in lines)

def main():
    p = argparse.ArgumentParser(description='Statistics for one numeric CSV column (count, sum, mean, median, min, max, stdev).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--column", required=True, help="Numeric column to summarise")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    reader = csv.DictReader(io.StringIO(read_input(a)))
    rows = list(reader)
    fields = reader.fieldnames or []
    emit(a, transform(rows, fields, a))

if __name__ == "__main__":
    main()
