#!/usr/bin/env python3
"""Ideal-gas pressure, moles and density from PV=nRT

Usage: python3 ideal_gas_state.py [--help] [options]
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
    R=8.314; vol=a.volume_l/1000; p=a.moles*R*a.temp_k/vol
    return f"pressure Pa: {p:.2f}\npressure atm: {p/101325:.4f}\nmolar volume L/mol: {a.volume_l/a.moles:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Ideal-gas pressure, moles and density from PV=nRT')
    p.add_argument("--moles", type=float, default=2.0, help='Amount mol')
    p.add_argument("--temp-k", type=float, default=300.0, help='Temperature K')
    p.add_argument("--volume-l", type=float, default=10.0, help='Volume litres')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
