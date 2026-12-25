#!/usr/bin/env python3
"""Solve a quadratic equation and classify its roots via the discriminant

Usage: python3 quadratic_roots_discriminant.py [--help] [options]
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
    d=a.b*a.b-4*a.a*a.c
    if a.a==0: return "not quadratic (a=0)"
    if d>0: r=[(-a.b-math.sqrt(d))/(2*a.a),(-a.b+math.sqrt(d))/(2*a.a)]; kind="two real roots"
    elif d==0: r=[-a.b/(2*a.a)]; kind="one repeated root"
    else: r=[]; kind="complex roots"
    return f"discriminant: {d:.6g}\nkind: {kind}\nroots: {r}" 


def main():
    p = argparse.ArgumentParser(description='Solve a quadratic equation and classify its roots via the discriminant')
    p.add_argument("--a", type=float, default=1.0, help='Coefficient of x^2')
    p.add_argument("--b", type=float, default=-5.0, help='Coefficient of x')
    p.add_argument("--c", type=float, default=6.0, help='Constant term')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
