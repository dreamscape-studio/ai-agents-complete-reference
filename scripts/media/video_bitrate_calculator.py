#!/usr/bin/env python3
# video_bitrate_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 video_bitrate_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate file size from bitrate and duration, or bitrate from size.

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

def run(a):
    seconds = a.minutes * 60
    if a.mbps is not None:
        size_mb = a.mbps * seconds / 8
        return "estimated_size: %.1f MB (%.2f GB)" % (size_mb, size_mb / 1024)
    if a.size_mb is not None and seconds:
        return "average_bitrate: %.2f Mbps" % (a.size_mb * 8 / seconds)
    raise SystemExit("error: give either --mbps or --size-mb")

def main():
    p = argparse.ArgumentParser(description='Estimate file size from bitrate and duration, or bitrate from size.')
    p.add_argument("--minutes", type=float, required=True, help="Duration in minutes")
    p.add_argument("--mbps", type=float, default=None, help="Bitrate in megabits/second")
    p.add_argument("--size-mb", type=float, default=None, help="File size in megabytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
