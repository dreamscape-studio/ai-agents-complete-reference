#!/usr/bin/env python3
# resolution_classify.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 resolution_classify.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Classify a resolution with common labels (720p, 1080p, 4K, ...).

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
    h = a.height
    label = ("8K UHD" if h >= 4320 else "4K UHD" if h >= 2160 else "1440p QHD" if h >= 1440
             else "1080p Full HD" if h >= 1080 else "720p HD" if h >= 720
             else "480p SD" if h >= 480 else "below SD")
    megapixels = a.width * a.height / 1_000_000
    return "%dx%d = %s, %.2f megapixels, aspect %.3f:1" % (
        a.width, a.height, label, megapixels, a.width / a.height if a.height else 0)

def main():
    p = argparse.ArgumentParser(description='Classify a resolution with common labels (720p, 1080p, 4K, ...).')
    p.add_argument("width", type=int, help="Width in pixels")
    p.add_argument("height", type=int, help="Height in pixels")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
