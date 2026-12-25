#!/usr/bin/env python3
"""Thin-lens image distance and magnification from object distance

Usage: python3 lens_equation_magnification.py [--help] [options]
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
    di=1/(1/a.focal_mm-1/a.object_mm); mag=-di/a.object_mm
    kind="real, inverted" if di>0 else "virtual, upright"
    return f"image distance mm: {di:.4f}\nmagnification: {mag:.4f}\nimage: {kind}" 


def main():
    p = argparse.ArgumentParser(description='Thin-lens image distance and magnification from object distance')
    p.add_argument("--focal-mm", type=float, default=50.0, help='Focal length mm')
    p.add_argument("--object-mm", type=float, default=200.0, help='Object distance mm')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
