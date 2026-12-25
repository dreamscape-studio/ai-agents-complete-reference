#!/usr/bin/env python3
# rename_batch_plan.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 rename_batch_plan.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Preview batch renames from a template like {n:03}-{name}{ext}. Preview only.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re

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
    out = ["rename plan (nothing is renamed by this script)", ""]
    top = [f for f in files if f.parent == root]
    for i, f in enumerate(top, 1):
        proposed = a.template
        proposed = re.sub(r"\{n:0(\d+)d\}", lambda m: str(i).zfill(int(m.group(1))), proposed)
        proposed = proposed.replace("{n}", str(i)).replace("{name}", f.stem).replace("{ext}", f.suffix)
        out.append("%s -> %s" % (f.name, proposed))
    return "\n".join(out)

def main():
    p = argparse.ArgumentParser(description='Preview batch renames from a template like {n:03}-{name}{ext}. Preview only.')
    p.add_argument("path", nargs="?", default=".", help="Directory to inspect (default: current directory)")
    p.add_argument("--template", default="{n:03}-{name}{ext}", help="Name template")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    root = Path(a.path)
    if not root.is_dir():
        raise SystemExit("error: not a directory: %s" % root)
    files, dirs = walk_tree(root)
    emit(a, report(root, files, dirs, a))

if __name__ == "__main__":
    main()
