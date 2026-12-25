#!/usr/bin/env python3
# file_organization_plan.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 file_organization_plan.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Propose category folders for files by extension. Plan only, moves nothing.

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

CATEGORIES = {".jpg": "images", ".jpeg": "images", ".png": "images", ".gif": "images",
              ".svg": "images", ".mp3": "audio", ".wav": "audio", ".mp4": "video",
              ".mov": "video", ".pdf": "documents", ".md": "documents", ".txt": "documents",
              ".docx": "documents", ".csv": "data", ".json": "data", ".zip": "archives",
              ".tar": "archives", ".gz": "archives", ".py": "code", ".js": "code",
              ".sh": "code", ".html": "code", ".css": "code"}
def report(root, files, dirs, a):
    out = ["organization plan (nothing is moved by this script)", ""]
    for f in files:
        if f.parent != root:
            continue
        category = CATEGORIES.get(f.suffix.lower(), "other")
        out.append("%s -> %s/%s" % (f.name, category, f.name))
    return "\n".join(out)

def main():
    p = argparse.ArgumentParser(description='Propose category folders for files by extension. Plan only, moves nothing.')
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
