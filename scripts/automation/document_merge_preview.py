#!/usr/bin/env python3
# document_merge_preview.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 document_merge_preview.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Fill a {{placeholder}} template from CSV rows; preview text only, sends nothing.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import csv, re

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def add_args(p):
    p.add_argument("template", help="Template text file with {{column}} placeholders")
    p.add_argument("data", help="CSV file with one row per document")
def run(a):
    template = Path(a.template).read_text(encoding="utf-8-sig")
    with open(a.data, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    docs = []
    for row in rows:
        docs.append(re.sub(r"\{\{(\w+)\}\}",
                           lambda m: str(row.get(m.group(1), "{{" + m.group(1) + "}}")),
                           template))
    return "\n\n---\n\n".join(docs)

def main():
    p = argparse.ArgumentParser(description='Fill a {{placeholder}} template from CSV rows; preview text only, sends nothing.')
    if "add_args" in globals():
        add_args(p)
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
