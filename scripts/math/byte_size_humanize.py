#!/usr/bin/env python3
# byte_size_humanize.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 byte_size_humanize.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Human-readable size for a byte count (binary and decimal units).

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

def human(n, base, units):
    for unit in units:
        if abs(n) < base:
            return "%.2f %s" % (n, unit)
        n /= base
    return "%.2f %s" % (n, units[-1])
def run(a):
    return ("binary: %s\ndecimal: %s"
            % (human(a.bytes, 1024, ["B", "KiB", "MiB", "GiB", "TiB", "PiB"]),
               human(a.bytes, 1000, ["B", "KB", "MB", "GB", "TB", "PB"])))

def main():
    p = argparse.ArgumentParser(description='Human-readable size for a byte count (binary and decimal units).')
    p.add_argument("bytes", type=float, help="Byte count")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
