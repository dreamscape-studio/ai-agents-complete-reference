#!/usr/bin/env python3
# podcast_episode_file_size.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 podcast_episode_file_size.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate podcast MP3 file size from bitrate and length.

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
    mb=a.bitrate_kbps*60*a.minutes/8/1000
    return f"estimated size={mb:.2f} MB at {a.bitrate_kbps:g} kbps for {a.minutes:g} min"

def main():
    p = argparse.ArgumentParser(description='Estimate podcast MP3 file size from bitrate and length.')
    p.add_argument("--bitrate-kbps", type=float, default=128, help='Bitrate kbps')
    p.add_argument("--minutes", type=float, default=45, help='Episode minutes')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
