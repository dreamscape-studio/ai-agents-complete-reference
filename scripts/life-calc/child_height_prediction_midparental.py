#!/usr/bin/env python3
"""Mid-parental predicted adult height for a child

Usage: python3 child_height_prediction_midparental.py [--help] [options]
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
    base=(a.father_cm+a.mother_cm)/2
    pred=base+6.5 if a.child.lower()=="son" else base-6.5
    return f"predicted adult height: {pred:.1f} cm\ntypical range: {pred-8.5:.1f}-{pred+8.5:.1f} cm" 


def main():
    p = argparse.ArgumentParser(description='Mid-parental predicted adult height for a child')
    p.add_argument("--father-cm", type=float, default=178.0, help='Father height cm')
    p.add_argument("--mother-cm", type=float, default=165.0, help='Mother height cm')
    p.add_argument("--child", type=str, default='son', help='son or daughter')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
