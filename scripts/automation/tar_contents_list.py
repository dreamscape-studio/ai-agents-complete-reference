#!/usr/bin/env python3
# tar_contents_list.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 tar_contents_list.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List TAR archive contents without extracting anything.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import tarfile

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def add_args(p):
    p.add_argument("archive", help="TAR file (optionally .gz/.bz2/.xz) to list")
def run(a):
    try:
        with tarfile.open(a.archive, "r:*") as tf:
            members = tf.getmembers()
    except tarfile.TarError as e:
        raise SystemExit("error: cannot read TAR: %s" % e)
    lines = ["entries: %d" % len(members)]
    for m in members:
        kind = "dir" if m.isdir() else "file"
        lines.append("%-4s %10d  %s" % (kind, m.size, m.name))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='List TAR archive contents without extracting anything.')
    if "add_args" in globals():
        add_args(p)
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
