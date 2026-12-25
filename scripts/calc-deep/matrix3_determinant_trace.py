#!/usr/bin/env python3
"""Determinant, trace and transpose of a 3x3 matrix given row-wise

Usage: python3 matrix3_determinant_trace.py [--help] [options]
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
    m=[[float(v) for v in r.split(",")] for r in a.rows.split(";")]
    det=(m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
         +m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
    tr=m[0][0]+m[1][1]+m[2][2]; trans=list(zip(*m))
    return f"determinant: {det:.6g}\ntrace: {tr:.6g}\ntranspose: {trans}" 


def main():
    p = argparse.ArgumentParser(description='Determinant, trace and transpose of a 3x3 matrix given row-wise')
    p.add_argument("--rows", type=str, default='1,2,3;0,4,5;1,0,6', help='Rows separated by ; values by ,')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
