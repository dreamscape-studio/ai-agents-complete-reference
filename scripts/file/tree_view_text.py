#!/usr/bin/env python3
# tree_view_text.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 tree_view_text.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Print a text tree of a directory up to a maximum depth.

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
    lines = [str(root)]
    def walk(path, prefix, depth):
        if depth > a.max_depth:
            return
        entries = sorted([e for e in path.iterdir() if e.name != ".git"],
                         key=lambda e: (e.is_file(), e.name.lower()))
        for i, e in enumerate(entries):
            last = i == len(entries) - 1
            lines.append(prefix + ("`-- " if last else "|-- ") + e.name + ("/" if e.is_dir() else ""))
            if e.is_dir() and not e.is_symlink():
                walk(e, prefix + ("    " if last else "|   "), depth + 1)
    walk(root, "", 1)
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Print a text tree of a directory up to a maximum depth.')
    p.add_argument("path", nargs="?", default=".", help="Directory to inspect (default: current directory)")
    p.add_argument("--max-depth", type=int, default=3, help="Maximum depth to show (default 3)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    root = Path(a.path)
    if not root.is_dir():
        raise SystemExit("error: not a directory: %s" % root)
    files, dirs = walk_tree(root)
    emit(a, report(root, files, dirs, a))

if __name__ == "__main__":
    main()
