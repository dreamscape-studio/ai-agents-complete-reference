#!/usr/bin/env python3
# unit_convert_data_size.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 unit_convert_data_size.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert data sizes between B, KB, MB, GB, TB and KiB/MiB/GiB/TiB.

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

BYTES = {"B": 1, "KB": 10**3, "MB": 10**6, "GB": 10**9, "TB": 10**12,
         "KiB": 1024, "MiB": 1024**2, "GiB": 1024**3, "TiB": 1024**4}
def run(a):
    result = a.value * BYTES[a.from_unit] / BYTES[a.to_unit]
    return "%g %s = %.6g %s" % (a.value, a.from_unit, result, a.to_unit)

def main():
    p = argparse.ArgumentParser(description='Convert data sizes between B, KB, MB, GB, TB and KiB/MiB/GiB/TiB.')
    p.add_argument("value", type=float, help="Size value")
    p.add_argument("--from-unit", choices=["B","KB","MB","GB","TB","KiB","MiB","GiB","TiB"],
                   default="MB", help="Source unit (default MB)")
    p.add_argument("--to-unit", choices=["B","KB","MB","GB","TB","KiB","MiB","GiB","TiB"],
                   default="MiB", help="Target unit (default MiB)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
