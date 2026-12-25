#!/usr/bin/env python3
"""Exact and cumulative binomial probabilities

Usage: python3 binomial_probability_exact.py [--help] [options]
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
    pmf=math.comb(a.n,a.k)*a.p**a.k*(1-a.p)**(a.n-a.k)
    cum=sum(math.comb(a.n,j)*a.p**j*(1-a.p)**(a.n-j) for j in range(a.k+1))
    return f"P(X={a.k}): {pmf:.6f}\nP(X<={a.k}): {cum:.6f}\nexpected: {a.n*a.p:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Exact and cumulative binomial probabilities')
    p.add_argument("--n", type=int, default=20, help='Trials')
    p.add_argument("--k", type=int, default=12, help='Successes')
    p.add_argument("--p", type=float, default=0.5, help='Success probability')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
