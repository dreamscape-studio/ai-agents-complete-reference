#!/usr/bin/env python3
# timecode_frame_convert.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 timecode_frame_convert.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert between frame count and timecode at a frame rate.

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
    if a.frames is not None:
        total_seconds, ff = divmod(a.frames, int(round(a.fps)))
        h, rem = divmod(total_seconds, 3600)
        m, s = divmod(rem, 60)
        return "%d frames at %g fps = %02d:%02d:%02d:%02d" % (a.frames, a.fps, h, m, s, ff)
    if a.timecode:
        parts = a.timecode.split(":")
        if len(parts) != 4:
            raise SystemExit("error: timecode must be HH:MM:SS:FF")
        h, m, s, ff = map(int, parts)
        frames = round(((h * 3600 + m * 60 + s) * a.fps) + ff)
        return "%s at %g fps = %d frames" % (a.timecode, a.fps, frames)
    raise SystemExit("error: give either --frames or --timecode")

def main():
    p = argparse.ArgumentParser(description='Convert between frame count and timecode at a frame rate.')
    p.add_argument("--fps", type=float, default=25, help="Frames per second (default 25)")
    p.add_argument("--frames", type=int, default=None, help="Frame count to convert")
    p.add_argument("--timecode", default=None, help="Timecode HH:MM:SS:FF to convert")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
