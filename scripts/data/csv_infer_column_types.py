#!/usr/bin/env python3
# csv_infer_column_types.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 csv_infer_column_types.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Infer a simple type per CSV column (integer, float, boolean, date, string).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re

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

def kind(v):
    if re.fullmatch(r"[+-]?\d+", v):
        return "integer"
    if re.fullmatch(r"[+-]?(\d+\.\d*|\.\d+)([eE][+-]?\d+)?", v):
        return "float"
    if v.lower() in ("true", "false", "yes", "no"):
        return "boolean"
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        return "date"
    return "string"
def transform(rows, fields, a):
    out = []
    for f in fields:
        kinds = {kind((r.get(f) or "").strip()) for r in rows if (r.get(f) or "").strip()}
        if kinds <= {"integer"}:
            label = "integer"
        elif kinds <= {"integer", "float"}:
            label = "float"
        elif len(kinds) == 1:
            label = kinds.pop()
        elif not kinds:
            label = "empty"
        else:
            label = "mixed/string"
        out.append("%s\t%s" % (f, label))
    return "\n".join(out)

def main():
    p = argparse.ArgumentParser(description='Infer a simple type per CSV column (integer, float, boolean, date, string).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    reader = csv.DictReader(io.StringIO(read_input(a)))
    rows = list(reader)
    fields = reader.fieldnames or []
    emit(a, transform(rows, fields, a))

if __name__ == "__main__":
    main()
