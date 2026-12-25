#!/usr/bin/env python3
"""Secant-method root finding for cos(x)-x without derivatives

Usage: python3 secant_method_root.py [--help] [options]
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
    fn=lambda x: math.cos(x)-x; x0,x1=a.x0,a.x1; rows=[]
    for k in range(a.steps):
        denom=fn(x1)-fn(x0)
        if abs(denom)<1e-14 or abs(fn(x1))<1e-12: break
        x2=x1-fn(x1)*(x1-x0)/denom; rows.append(f"step {k+1}: x={x2:.10f}")
        x0,x1=x1,x2
    return "\n".join(rows)+f"\nf(root): {fn(x1):.3e}" 


def main():
    p = argparse.ArgumentParser(description='Secant-method root finding for cos(x)-x without derivatives')
    p.add_argument("--x0", type=float, default=0.0, help='First starting point')
    p.add_argument("--x1", type=float, default=1.0, help='Second starting point')
    p.add_argument("--steps", type=int, default=8, help='Iterations')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
