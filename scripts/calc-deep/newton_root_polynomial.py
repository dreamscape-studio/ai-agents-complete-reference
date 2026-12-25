#!/usr/bin/env python3
"""Approximate a polynomial root with Newton-Raphson iterations

Usage: python3 newton_root_polynomial.py [--help] [options]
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
    x=a.guess; rows=[]
    for k in range(max(1,a.steps)):
        fx=x**3-2*x-5; dfx=3*x*x-2
        if dfx==0: break
        x=x-fx/dfx; rows.append(f"step {k+1}: x={x:.10f} f(x)={x**3-2*x-5:.3e}")
    return "f(x)=x^3-2x-5\n" + "\n".join(rows)


def main():
    p = argparse.ArgumentParser(description='Approximate a polynomial root with Newton-Raphson iterations')
    p.add_argument("--guess", type=float, default=1.5, help='Starting guess')
    p.add_argument("--steps", type=int, default=8, help='Iterations')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
