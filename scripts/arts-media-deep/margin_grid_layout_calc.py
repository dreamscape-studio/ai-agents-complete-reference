#!/usr/bin/env python3
# margin_grid_layout_calc.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 margin_grid_layout_calc.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute column widths for a page grid layout.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
All arguments have demo defaults, so running with no arguments works.
"""
import argparse, math, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    content=a.page_width-2*a.margin; col=(content-(a.columns-1)*a.gutter)/max(a.columns,1)
    return f"content width={content:.1f}; column width={col:.2f}; gutter={a.gutter:g}"

def main():
    p = argparse.ArgumentParser(description='Compute column widths for a page grid layout.')
    p.add_argument("--page-width", type=float, default=1200, help='Page width units')
    p.add_argument("--margin", type=float, default=60, help='Side margin each')
    p.add_argument("--columns", type=int, default=12, help='Columns')
    p.add_argument("--gutter", type=float, default=24, help='Gutter width')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
