#!/usr/bin/env python3
# animation_frames_duration.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 animation_frames_duration.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute animation frame count and drawings needed.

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
    frames=a.seconds*a.fps; drawings=frames/2 if a.on_twos else frames
    return f"frames={frames:.0f}; drawings needed={math.ceil(drawings)}"

def main():
    p = argparse.ArgumentParser(description='Compute animation frame count and drawings needed.')
    p.add_argument("--seconds", type=float, default=10, help='Duration seconds')
    p.add_argument("--fps", type=float, default=24, help='Frames per second')
    p.add_argument("--on-twos", type=int, default=1, help='1 if animating on twos, else 0')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
