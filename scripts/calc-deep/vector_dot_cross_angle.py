#!/usr/bin/env python3
"""Dot product, cross product magnitude and angle between 3D vectors

Usage: python3 vector_dot_cross_angle.py [--help] [options]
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
    u=[float(x) for x in a.u.split(",")]; v=[float(x) for x in a.v.split(",")]
    dot=sum(x*y for x,y in zip(u,v))
    cross=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
    nu=math.sqrt(sum(x*x for x in u)); nv=math.sqrt(sum(x*x for x in v))
    ang=math.degrees(math.acos(max(-1,min(1,dot/(nu*nv)))))
    return f"dot: {dot:.6g}\ncross: {cross}\n|u|: {nu:.6f} |v|: {nv:.6f}\nangle degrees: {ang:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Dot product, cross product magnitude and angle between 3D vectors')
    p.add_argument("--u", type=str, default='1,2,3', help='Vector u')
    p.add_argument("--v", type=str, default='4,-1,2', help='Vector v')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
