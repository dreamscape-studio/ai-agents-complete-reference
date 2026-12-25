#!/usr/bin/env python3
# source_lines_by_language.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 source_lines_by_language.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Count files and lines grouped by a small language/extension map.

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

LANG = {".py": "Python", ".js": "JavaScript", ".ts": "TypeScript", ".sh": "Shell",
        ".md": "Markdown", ".html": "HTML", ".css": "CSS", ".json": "JSON",
        ".c": "C", ".cpp": "C++", ".java": "Java", ".kt": "Kotlin", ".rs": "Rust",
        ".go": "Go", ".rb": "Ruby", ".php": "PHP", ".sql": "SQL", ".toml": "TOML",
        ".yaml": "YAML", ".yml": "YAML", ".xml": "XML", ".txt": "Text"}
def report(root, files, dirs, a):
    stats = {}
    for f in files:
        lang = LANG.get(f.suffix.lower())
        if not lang or f.is_symlink():
            continue
        lines = f.read_bytes().count(b"\n")
        entry = stats.setdefault(lang, [0, 0])
        entry[0] += 1; entry[1] += lines
    rows = sorted(stats.items(), key=lambda kv: kv[1][1], reverse=True)
    return "\n".join("%-12s %5d files  %7d lines" % (lang, c, n) for lang, (c, n) in rows) \
        or "no recognised source files"

def main():
    p = argparse.ArgumentParser(description='Count files and lines grouped by a small language/extension map.')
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
