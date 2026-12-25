#!/usr/bin/env python3
# long_lines_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 long_lines_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Find lines over a length limit across text files in a tree.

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
    out = []
    for f in files:
        if f.is_symlink():
            continue
        data = f.read_bytes()
        if b"\x00" in data[:4096]:
            continue
        for i, ln in enumerate(data.decode("utf-8", "replace").splitlines(), 1):
            if len(ln) > a.max:
                out.append("%s:%d  %d chars" % (f.relative_to(root), i, len(ln)))
    return "\n".join(out) or "no lines over %d characters" % a.max

def main():
    p = argparse.ArgumentParser(description='Find lines over a length limit across text files in a tree.')
    p.add_argument("path", nargs="?", default=".", help="Directory to inspect (default: current directory)")
    p.add_argument("--max", type=int, default=120, help="Length limit (default 120)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    root = Path(a.path)
    if not root.is_dir():
        raise SystemExit("error: not a directory: %s" % root)
    files, dirs = walk_tree(root)
    emit(a, report(root, files, dirs, a))

if __name__ == "__main__":
    main()
