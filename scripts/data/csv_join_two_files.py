#!/usr/bin/env python3
# csv_join_two_files.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 csv_join_two_files.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Inner-join two CSV files on a shared key column.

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
    p.add_argument("left", help="Left CSV file")
    p.add_argument("right", help="Right CSV file")
    p.add_argument("--key", required=True, help="Shared key column name")
def load(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        return reader.fieldnames or [], list(reader)
def run(a):
    lf, lrows = load(a.left)
    rf, rrows = load(a.right)
    if a.key not in lf or a.key not in rf:
        raise SystemExit("error: key column %r must exist in both files" % a.key)
    index = {}
    for r in rrows:
        index.setdefault(r[a.key], []).append(r)
    out_fields = lf + [f for f in rf if f != a.key]
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=out_fields, lineterminator="\n")
    w.writeheader()
    for l in lrows:
        for r in index.get(l[a.key], []):
            merged = dict(l)
            merged.update({f: r[f] for f in rf if f != a.key})
            w.writerow(merged)
    return buf.getvalue()

def main():
    p = argparse.ArgumentParser(description='Inner-join two CSV files on a shared key column.')
    if "add_args" in globals():
        add_args(p)
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
