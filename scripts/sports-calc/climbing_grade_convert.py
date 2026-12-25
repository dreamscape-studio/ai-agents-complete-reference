#!/usr/bin/env python3
# climbing_grade_convert.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 climbing_grade_convert.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert a French sport climbing grade number to a rough YDS band.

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
    table={(5,0):"5.9",(5,1):"5.10a",(5,2):"5.10b",(6,0):"5.10b",(6,1):"5.10c",(6,2):"5.10d",(7,0):"5.11d",(7,1):"5.12a",(7,2):"5.12b",(8,0):"5.13b",(8,1):"5.13c",(8,2):"5.13d"}
    key=(a.french_number,min(max(a.letter_index,0),2))
    return f"French {key[0]}{'abc'[key[1]]} approx YDS {table.get(key,'outside built-in table (5a-8c)')} (approximate)"

def main():
    p = argparse.ArgumentParser(description='Convert a French sport climbing grade number to a rough YDS band.')
    p.add_argument("--french-number", type=int, default=6, help='French grade number, e.g. 6 for 6a')
    p.add_argument("--letter-index", type=int, default=0, help='Letter index 0=a,1=b,2=c')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
