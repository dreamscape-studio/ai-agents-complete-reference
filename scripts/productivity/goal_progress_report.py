#!/usr/bin/env python3
# goal_progress_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 goal_progress_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Progress bars from a CSV with goal,target,current columns.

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
    for col in ("goal", "target", "current"):
        require_column(fields, col)
    lines = []
    for r in rows:
        try:
            target, current = float(r["target"]), float(r["current"])
        except ValueError:
            continue
        pct = 100.0 * current / target if target else 0.0
        filled = max(0, min(20, int(pct / 5)))
        bar = "#" * filled + "-" * (20 - filled)
        lines.append("%-24s [%s] %.1f%% (%g/%g)" % (r["goal"], bar, pct, current, target))
    return "\n".join(lines) or "no goal rows"

def main():
    p = argparse.ArgumentParser(description='Progress bars from a CSV with goal,target,current columns.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    reader = csv.DictReader(io.StringIO(read_input(a)))
    rows = list(reader)
    fields = reader.fieldnames or []
    emit(a, transform(rows, fields, a))

if __name__ == "__main__":
    main()
