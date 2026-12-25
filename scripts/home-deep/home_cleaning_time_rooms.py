#!/usr/bin/env python3
# home_cleaning_time_rooms.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 home_cleaning_time_rooms.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate cleaning time from rooms and minutes per room.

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
    total=a.rooms*a.minutes_per_room+a.bathrooms*a.minutes_per_bathroom
    return f"estimated cleaning time={total:.0f} min ({total/60:.2f} h)"

def main():
    p = argparse.ArgumentParser(description='Estimate cleaning time from rooms and minutes per room.')
    p.add_argument("--rooms", type=int, default=6, help='Rooms')
    p.add_argument("--minutes-per-room", type=float, default=20, help='Minutes per room')
    p.add_argument("--bathrooms", type=int, default=2, help='Bathrooms')
    p.add_argument("--minutes-per-bathroom", type=float, default=30, help='Minutes per bathroom')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
