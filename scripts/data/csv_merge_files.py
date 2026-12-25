#!/usr/bin/env python3
# csv_merge_files.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 csv_merge_files.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Merge several CSV files that share the same header row.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import csv, io

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def add_args(p):
    p.add_argument("inputs", nargs="+", help="CSV files to merge, in order")
def run(a):
    fields, rows = None, []
    for path in a.inputs:
        with open(path, newline="", encoding="utf-8-sig") as fh:
            reader = csv.DictReader(fh)
            if fields is None:
                fields = reader.fieldnames or []
            elif (reader.fieldnames or []) != fields:
                raise SystemExit("error: header mismatch in %s" % path)
            rows.extend(reader)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=fields or [], lineterminator="\n")
    w.writeheader(); w.writerows(rows)
    return buf.getvalue()

def main():
    p = argparse.ArgumentParser(description='Merge several CSV files that share the same header row.')
    if "add_args" in globals():
        add_args(p)
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
