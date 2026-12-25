#!/usr/bin/env python3
# prime_factorization.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 prime_factorization.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Prime factorisation of an integer.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import math

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    n = abs(a.number)
    if n < 2:
        return "%d has no prime factors" % a.number
    factors, d, rest = [], 2, n
    while d * d <= rest:
        while rest % d == 0:
            factors.append(d); rest //= d
        d += 1 if d == 2 else 2
    if rest > 1:
        factors.append(rest)
    return "%d = %s" % (a.number, " x ".join(map(str, factors)))

def main():
    p = argparse.ArgumentParser(description='Prime factorisation of an integer.')
    p.add_argument("number", type=int, help="Integer to factorise")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
