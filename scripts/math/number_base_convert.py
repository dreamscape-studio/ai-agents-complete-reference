#!/usr/bin/env python3
# number_base_convert.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 number_base_convert.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert an integer between bases 2-36.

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

DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"
def run(a):
    if not (2 <= a.from_base <= 36 and 2 <= a.to_base <= 36):
        raise SystemExit("error: bases must be 2-36")
    try:
        n = int(a.value.strip(), a.from_base)
    except ValueError:
        raise SystemExit("error: %r is not valid in base %d" % (a.value, a.from_base))
    if n == 0:
        result = "0"
    else:
        sign = "-" if n < 0 else ""
        n, chars = abs(n), []
        while n:
            n, rem = divmod(n, a.to_base)
            chars.append(DIGITS[rem])
        result = sign + "".join(reversed(chars))
    return "%s (base %d) = %s (base %d)" % (a.value, a.from_base, result, a.to_base)

def main():
    p = argparse.ArgumentParser(description='Convert an integer between bases 2-36.')
    p.add_argument("value", help="Number text, e.g. ff or 1010")
    p.add_argument("--from-base", type=int, default=10, help="Source base 2-36 (default 10)")
    p.add_argument("--to-base", type=int, default=16, help="Target base 2-36 (default 16)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
