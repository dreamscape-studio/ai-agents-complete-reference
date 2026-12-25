#!/usr/bin/env python3
# video_file_size_bitrate_duration.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 video_file_size_bitrate_duration.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate video file size from bitrate and duration.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
All arguments have demo defaults, so running with no arguments works.
"""
import argparse, math, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    mb=a.bitrate_mbps*60*a.minutes/8
    return f"estimated size={mb:.2f} MB ({mb/1024:.3f} GiB) for {a.minutes:g} min at {a.bitrate_mbps:g} Mbps"

def main():
    p = argparse.ArgumentParser(description='Estimate video file size from bitrate and duration.')
    p.add_argument("--bitrate-mbps", type=float, default=25, help='Bitrate Mbit/s')
    p.add_argument("--minutes", type=float, default=10, help='Duration minutes')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
