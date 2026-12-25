#!/usr/bin/env python3
"""Packing material cost per order from box, fill and tape

Usage: python3 packing_material_cost_order.py [--help] [options]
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
    per=a.box_cost+a.fill_cost+a.tape_m*a.tape_cost_per_m
    return f"cost per order: {per:.4f}\ntotal for {a.orders} orders: {per*a.orders:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Packing material cost per order from box, fill and tape')
    p.add_argument("--box-cost", type=float, default=0.85, help='Box cost')
    p.add_argument("--fill-cost", type=float, default=0.3, help='Void fill cost')
    p.add_argument("--tape-m", type=float, default=1.2, help='Tape metres per order')
    p.add_argument("--tape-cost-per-m", type=float, default=0.04, help='Tape cost per metre')
    p.add_argument("--orders", type=int, default=500, help='Orders')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
