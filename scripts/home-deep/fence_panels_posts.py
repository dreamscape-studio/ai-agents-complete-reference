#!/usr/bin/env python3
# fence_panels_posts.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 fence_panels_posts.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute fence panels and posts for a run.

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
    panels=math.ceil(a.length_m/max(a.panel_width_m,1e-9)); posts=panels+1
    return f"panels={panels}; posts={posts} (straight run, one post per junction plus ends)"

def main():
    p = argparse.ArgumentParser(description='Compute fence panels and posts for a run.')
    p.add_argument("--length-m", type=float, default=20, help='Fence length m')
    p.add_argument("--panel-width-m", type=float, default=1.8, help='Panel width m')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
