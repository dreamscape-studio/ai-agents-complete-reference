#!/usr/bin/env python3
# prime_gap_list.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 prime_gap_list.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Primes up to a limit and the largest prime gap.

Usage: python3 prime_gap_list.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    def is_prime(n):
        return n>1 and all(n%d for d in range(2,int(n**0.5)+1))
    primes=[n for n in range(2,a.limit+1) if is_prime(n)]
    gaps=[(primes[i+1]-primes[i],primes[i],primes[i+1]) for i in range(len(primes)-1)]
    big=max(gaps)
    return f"primes_up_to_{a.limit}: {len(primes)}\nlargest_gap: {big[0]} between {big[1]} and {big[2]}\ntwin_prime_pairs: {sum(1 for g in gaps if g[0]==2)}"


def main():
    p = argparse.ArgumentParser(description='Primes up to a limit and the largest prime gap')
    p.add_argument("--limit", type=int, default=200, help='Upper limit')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
