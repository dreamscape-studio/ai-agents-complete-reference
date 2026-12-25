#!/usr/bin/env python3
# manifest_verify.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 manifest_verify.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Verify a directory against a manifest CSV (path,size,sha256). Report only.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import csv, hashlib

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def add_args(p):
    p.add_argument("manifest", help="Manifest CSV with path,size,sha256 columns")
    p.add_argument("path", nargs="?", default=".", help="Directory to verify (default: current)")
def run(a):
    root = Path(a.path)
    expected = {}
    with open(a.manifest, newline="", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            expected[row["path"]] = row
    ok = missing = changed = 0
    lines = []
    for rel, row in sorted(expected.items()):
        f = root / rel
        if not f.is_file():
            missing += 1; lines.append("MISSING  " + rel); continue
        digest = hashlib.sha256(f.read_bytes()).hexdigest()
        if digest != row["sha256"]:
            changed += 1; lines.append("CHANGED  " + rel)
        else:
            ok += 1
    lines.append("ok: %d  missing: %d  changed: %d" % (ok, missing, changed))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Verify a directory against a manifest CSV (path,size,sha256). Report only.')
    if "add_args" in globals():
        add_args(p)
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
