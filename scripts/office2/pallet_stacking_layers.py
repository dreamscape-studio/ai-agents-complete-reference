#!/usr/bin/env python3
"""Cartons per pallet layer and layers under a height limit

Usage: python3 pallet_stacking_layers.py [--help] [options]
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
    option1=int(a.pallet_l//a.carton_l)*int(a.pallet_w//a.carton_w)
    option2=int(a.pallet_l//a.carton_w)*int(a.pallet_w//a.carton_l)
    per_layer=max(option1,option2); layers=int(a.max_height//a.carton_h)
    return f"per layer (best orientation): {per_layer}\nlayers: {layers}\ncartons per pallet: {per_layer*layers}" 


def main():
    p = argparse.ArgumentParser(description='Cartons per pallet layer and layers under a height limit')
    p.add_argument("--pallet-l", type=float, default=120.0, help='Pallet length cm')
    p.add_argument("--pallet-w", type=float, default=100.0, help='Pallet width cm')
    p.add_argument("--carton-l", type=float, default=40.0, help='Carton length cm')
    p.add_argument("--carton-w", type=float, default=30.0, help='Carton width cm')
    p.add_argument("--carton-h", type=float, default=25.0, help='Carton height cm')
    p.add_argument("--max-height", type=float, default=180.0, help='Max stack height cm')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
