#!/usr/bin/env python3
"""Reynolds number and flow regime for pipe flow

Usage: python3 reynolds_number_flow.py [--help] [options]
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
    re=a.density*a.velocity*a.diameter_m/a.viscosity
    regime="laminar" if re<2300 else ("transitional" if re<4000 else "turbulent")
    return f"Reynolds number: {re:.2f}\nregime: {regime}" 


def main():
    p = argparse.ArgumentParser(description='Reynolds number and flow regime for pipe flow')
    p.add_argument("--density", type=float, default=1000.0, help='Density kg/m^3')
    p.add_argument("--velocity", type=float, default=1.5, help='Velocity m/s')
    p.add_argument("--diameter-m", type=float, default=0.05, help='Pipe diameter m')
    p.add_argument("--viscosity", type=float, default=0.001, help='Dynamic viscosity Pa s')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
