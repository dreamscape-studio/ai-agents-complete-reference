#!/usr/bin/env python3
"""Continued-fraction expansion and convergents of a real number

Usage: python3 continued_fraction_approx.py [--help] [options]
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
    x=a.value; terms=[]; conv=[]
    p0,p1=0,1; q0,q1=1,0
    for _ in range(a.terms):
        t=math.floor(x); terms.append(t)
        p0,p1=p1,t*p1+p0; q0,q1=q1,t*q1+q0; conv.append(f"{p1}/{q1}={p1/q1:.8f}")
        frac=x-t
        if frac<1e-12: break
        x=1/frac
    return f"terms: {terms}\nconvergents:\n" + "\n".join(conv)


def main():
    p = argparse.ArgumentParser(description='Continued-fraction expansion and convergents of a real number')
    p.add_argument("--value", type=float, default=3.141592653589793, help='Real value')
    p.add_argument("--terms", type=int, default=8, help='Terms to show')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
