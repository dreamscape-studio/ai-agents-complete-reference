#!/usr/bin/env python3
"""Moment of inertia for rod, disk, sphere and hoop of equal mass and size

Usage: python3 moment_inertia_shapes.py [--help] [options]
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
    m,r=a.mass,a.radius_m
    return (f"solid disk: {0.5*m*r*r:.6f} kg m^2\nhoop: {m*r*r:.6f}\nsolid sphere: {0.4*m*r*r:.6f}\n"
            f"rod about centre (length 2r): {m*(2*r)**2/12:.6f}")


def main():
    p = argparse.ArgumentParser(description='Moment of inertia for rod, disk, sphere and hoop of equal mass and size')
    p.add_argument("--mass", type=float, default=4.0, help='Mass kg')
    p.add_argument("--radius-m", type=float, default=0.5, help='Radius or half-length m')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
