#!/usr/bin/env python3
# html_tables_to_csv.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 html_tables_to_csv.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert tables in a saved HTML file to CSV blocks.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import csv, io, re, html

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

def transform(text, a):
    tables = re.findall(r"<table[^>]*>(.*?)</table>", text, re.I | re.S)
    if not tables:
        return "no tables found"
    blocks = []
    for table in tables:
        buf = io.StringIO()
        writer = csv.writer(buf, lineterminator="\n")
        for row in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.I | re.S):
            cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row, re.I | re.S)
            writer.writerow([html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in cells])
        blocks.append(buf.getvalue().strip())
    return "\n\n".join(blocks)

def main():
    p = argparse.ArgumentParser(description='Convert tables in a saved HTML file to CSV blocks.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
