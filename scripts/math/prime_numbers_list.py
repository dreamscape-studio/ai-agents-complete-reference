#!/usr/bin/env python3
# prime_numbers_list.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 prime_numbers_list.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List prime numbers up to a limit (sieve of Eratosthenes).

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
    n = a.limit
    if n < 2:
        return "no primes up to %d" % n
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i*i:n+1:i] = [False] * len(range(i * i, n + 1, i))
    primes = [i for i, ok in enumerate(sieve) if ok]
    return "count: %d\n%s" % (len(primes), " ".join(map(str, primes)))

def main():
    p = argparse.ArgumentParser(description='List prime numbers up to a limit (sieve of Eratosthenes).')
    p.add_argument("--limit", type=int, default=100, help="Upper limit (default 100)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
