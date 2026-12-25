#!/usr/bin/env python3
"""Modular inverse of a number modulo m, when it exists

Usage: python3 modular_inverse_egcd.py [--help] [options]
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
    if math.gcd(a.value,a.modulus)!=1: return "no inverse (not coprime)"
    inv=pow(a.value,-1,a.modulus)
    return f"inverse: {inv}\ncheck: {a.value}*{inv} mod {a.modulus} = {a.value*inv%a.modulus}" 


def main():
    p = argparse.ArgumentParser(description='Modular inverse of a number modulo m, when it exists')
    p.add_argument("--value", type=int, default=17, help='Value')
    p.add_argument("--modulus", type=int, default=3120, help='Modulus')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
