#!/usr/bin/env python3
# total_size_by_extension.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 total_size_by_extension.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Total bytes and file count grouped by file extension.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
from collections import defaultdict

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

import os
def walk_tree(root):
    files, dirs = [], []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d != ".git")
        for d in dirnames:
            dirs.append(Path(dirpath) / d)
        for f in sorted(filenames):
            files.append(Path(dirpath) / f)
    return sorted(files), sorted(dirs)
def human(n):
    for unit in ("B", "KiB", "MiB", "GiB", "TiB"):
        if n < 1024 or unit == "TiB":
            return "%.1f %s" % (n, unit) if unit != "B" else "%d B" % n
        n /= 1024.0

def report(root, files, dirs, a):
    totals, counts = defaultdict(int), defaultdict(int)
    for f in files:
        ext = f.suffix.lower() or "(none)"
        counts[ext] += 1
        if not f.is_symlink():
            totals[ext] += f.stat().st_size
    rows = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)
    return "\n".join("%-12s %6d files  %10s" % (ext, counts[ext], human(size)) for ext, size in rows)

def main():
    p = argparse.ArgumentParser(description='Total bytes and file count grouped by file extension.')
    p.add_argument("path", nargs="?", default=".", help="Directory to inspect (default: current directory)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    root = Path(a.path)
    if not root.is_dir():
        raise SystemExit("error: not a directory: %s" % root)
    files, dirs = walk_tree(root)
    emit(a, report(root, files, dirs, a))

if __name__ == "__main__":
    main()
