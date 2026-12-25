#!/usr/bin/env python3
# zip_contents_list.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 zip_contents_list.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List ZIP archive contents without extracting anything.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import zipfile

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def add_args(p):
    p.add_argument("archive", help="ZIP file to list")
def run(a):
    try:
        with zipfile.ZipFile(a.archive) as zf:
            infos = zf.infolist()
    except zipfile.BadZipFile as e:
        raise SystemExit("error: not a ZIP file: %s" % e)
    lines = ["entries: %d" % len(infos)]
    for info in infos:
        lines.append("%10d -> %10d  %s" % (info.compress_size, info.file_size, info.filename))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='List ZIP archive contents without extracting anything.')
    if "add_args" in globals():
        add_args(p)
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
