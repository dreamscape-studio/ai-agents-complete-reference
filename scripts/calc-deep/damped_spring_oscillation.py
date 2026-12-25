#!/usr/bin/env python3
"""Damped spring-mass oscillation: frequency, damping ratio, decay envelope

Usage: python3 damped_spring_oscillation.py [--help] [options]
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
    wn=math.sqrt(a.stiffness/a.mass); zeta=a.damping/(2*math.sqrt(a.stiffness*a.mass))
    wd=wn*math.sqrt(max(0,1-zeta*zeta))
    regime="underdamped" if zeta<1 else "critically/overdamped"
    return f"natural freq rad/s: {wn:.6f} ({wn/(2*math.pi):.4f} Hz)\ndamping ratio: {zeta:.6f} ({regime})\ndamped freq rad/s: {wd:.6f}" 


def main():
    p = argparse.ArgumentParser(description='Damped spring-mass oscillation: frequency, damping ratio, decay envelope')
    p.add_argument("--mass", type=float, default=2.0, help='Mass kg')
    p.add_argument("--stiffness", type=float, default=50.0, help='Spring constant N/m')
    p.add_argument("--damping", type=float, default=1.0, help='Damping coefficient')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
