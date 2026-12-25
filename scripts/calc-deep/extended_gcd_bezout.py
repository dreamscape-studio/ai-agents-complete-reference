#!/usr/bin/env python3
"""Extended Euclidean algorithm: gcd with Bezout coefficients

Usage: python3 extended_gcd_bezout.py [--help] [options]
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
    old_r,r=a.a_val,a.b_val; old_s,s=1,0; old_t,t=0,1
    while r:
        q=old_r//r; old_r,r=r,old_r-q*r; old_s,s=s,old_s-q*s; old_t,t=t,old_t-q*t
    return f"gcd: {old_r}\nBezout: {old_s}*{a.a_val} + {old_t}*{a.b_val} = {old_s*a.a_val+old_t*a.b_val}\nlcm: {abs(a.a_val*a.b_val)//old_r}" 


def main():
    p = argparse.ArgumentParser(description='Extended Euclidean algorithm: gcd with Bezout coefficients')
    p.add_argument("--a-val", type=int, default=240, help='First integer')
    p.add_argument("--b-val", type=int, default=46, help='Second integer')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
