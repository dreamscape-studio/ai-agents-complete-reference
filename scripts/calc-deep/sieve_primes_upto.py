#!/usr/bin/env python3
"""Sieve of Eratosthenes: primes up to N with prime gaps

Usage: python3 sieve_primes_upto.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    n=max(2,a.limit); sieve=[True]*(n+1); sieve[0]=sieve[1]=False
    for p in range(2,int(n**0.5)+1):
        if sieve[p]:
            for m in range(p*p,n+1,p): sieve[m]=False
    primes=[k for k,v in enumerate(sieve) if v]
    gaps=[primes[k+1]-primes[k] for k in range(len(primes)-1)]
    return f"count: {len(primes)}\nlargest prime: {primes[-1]}\nmax gap: {max(gaps) if gaps else 0}\nprimes: {primes}" 


def main():
    p = argparse.ArgumentParser(description='Sieve of Eratosthenes: primes up to N with prime gaps')
    p.add_argument("--limit", type=int, default=100, help='Upper limit')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
