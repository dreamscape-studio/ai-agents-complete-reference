#!/usr/bin/env python3
"""Prime factorisation by trial division with divisor count

Usage: python3 prime_factorization_trial.py [--help] [options]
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
    n=abs(a.number); factors={}; d=2
    while d*d<=n:
        while n%d==0: factors[d]=factors.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: factors[n]=factors.get(n,0)+1
    divs=1
    for e in factors.values(): divs*=e+1
    expr=" * ".join(f"{p}^{e}" for p,e in factors.items())
    return f"{a.number} = {expr}\ndistinct primes: {len(factors)}\ndivisor count: {divs}" 


def main():
    p = argparse.ArgumentParser(description='Prime factorisation by trial division with divisor count')
    p.add_argument("--number", type=int, default=360360, help='Integer to factorise')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
