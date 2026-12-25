#!/usr/bin/env python3
# workflow_toposort.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 workflow_toposort.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Order workflow steps from a step,depends_on CSV (topological sort).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
from collections import defaultdict, deque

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
    for col in ("step", "depends_on"):
        require_column(fields, col)
    deps = {}
    for r in rows:
        step = r["step"].strip()
        raw = (r["depends_on"] or "").strip()
        deps[step] = [d.strip() for d in raw.split(";") if d.strip()] if raw else []
    for step, ds in deps.items():
        for d in ds:
            deps.setdefault(d, [])
    indegree = {s: 0 for s in deps}
    followers = defaultdict(list)
    for step, ds in deps.items():
        for d in ds:
            followers[d].append(step)
            indegree[step] += 1
    queue = deque(sorted(s for s, deg in indegree.items() if deg == 0))
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in sorted(followers[node]):
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    if len(order) != len(deps):
        raise SystemExit("error: dependency cycle detected")
    return "\n".join("%d. %s" % (i + 1, s) for i, s in enumerate(order))

def main():
    p = argparse.ArgumentParser(description='Order workflow steps from a step,depends_on CSV (topological sort).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    reader = csv.DictReader(io.StringIO(read_input(a)))
    rows = list(reader)
    fields = reader.fieldnames or []
    emit(a, transform(rows, fields, a))

if __name__ == "__main__":
    main()
