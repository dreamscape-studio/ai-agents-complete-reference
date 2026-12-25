#!/usr/bin/env python3
"""Poisson probability of k events and of at most k events

Usage: python3 poisson_probability_events.py [--help] [options]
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
    pmf=math.exp(-a.rate)*a.rate**a.k/math.factorial(a.k)
    cum=sum(math.exp(-a.rate)*a.rate**j/math.factorial(j) for j in range(a.k+1))
    return f"P(X={a.k}): {pmf:.6f}\nP(X<={a.k}): {cum:.6f}" 


def main():
    p = argparse.ArgumentParser(description='Poisson probability of k events and of at most k events')
    p.add_argument("--rate", type=float, default=4.0, help='Mean events lambda')
    p.add_argument("--k", type=int, default=6, help='Event count k')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
