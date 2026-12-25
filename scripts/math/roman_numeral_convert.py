#!/usr/bin/env python3
# roman_numeral_convert.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 roman_numeral_convert.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert between decimal integers and Roman numerals (1-3999).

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

TABLE = [(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),(100,"C"),(90,"XC"),(50,"L"),
         (40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]
def to_roman(n):
    out = []
    for value, symbol in TABLE:
        while n >= value:
            out.append(symbol); n -= value
    return "".join(out)
def from_roman(s):
    values = dict((symbol, value) for value, symbol in TABLE if len(symbol) == 1)
    total, prev = 0, 0
    for ch in reversed(s):
        if ch not in values:
            raise SystemExit("error: invalid Roman numeral: %r" % s)
        v = values[ch]
        total += -v if v < prev else v
        prev = max(prev, v)
    return total
def run(a):
    s = a.value.strip()
    if s.isdigit():
        n = int(s)
        if not 1 <= n <= 3999:
            raise SystemExit("error: integer must be 1-3999")
        return "%d = %s" % (n, to_roman(n))
    n = from_roman(s.upper())
    if to_roman(n) != s.upper():
        raise SystemExit("error: non-standard Roman numeral: %r" % s)
    return "%s = %d" % (s.upper(), n)

def main():
    p = argparse.ArgumentParser(description='Convert between decimal integers and Roman numerals (1-3999).')
    p.add_argument("value", help="Integer 1-3999 or a Roman numeral such as XIV")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
