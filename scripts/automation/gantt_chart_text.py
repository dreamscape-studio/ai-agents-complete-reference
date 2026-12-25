#!/usr/bin/env python3
# gantt_chart_text.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 gantt_chart_text.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""ASCII Gantt chart from a task,start,end CSV (dates YYYY-MM-DD).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
from datetime import datetime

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

def parse(s):
    return datetime.strptime(s.strip(), "%Y-%m-%d").date()
def transform(rows, fields, a):
    for col in ("task", "start", "end"):
        require_column(fields, col)
    tasks = [(r["task"], parse(r["start"]), parse(r["end"])) for r in rows]
    if not tasks:
        return "no tasks"
    first = min(t[1] for t in tasks)
    last = max(t[2] for t in tasks)
    span = max((last - first).days + 1, 1)
    width = 50
    lines = ["%s to %s (%d days)" % (first, last, span)]
    for name, start, end in tasks:
        offset = int((start - first).days / span * width)
        length = max(int(((end - start).days + 1) / span * width), 1)
        lines.append("%-20s |%s%s|" % (name[:20], " " * offset, "#" * length))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='ASCII Gantt chart from a task,start,end CSV (dates YYYY-MM-DD).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    reader = csv.DictReader(io.StringIO(read_input(a)))
    rows = list(reader)
    fields = reader.fieldnames or []
    emit(a, transform(rows, fields, a))

if __name__ == "__main__":
    main()
