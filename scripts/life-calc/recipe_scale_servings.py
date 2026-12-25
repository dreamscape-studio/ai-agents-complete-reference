#!/usr/bin/env python3
"""Scale recipe ingredient quantities to a new serving count

Usage: python3 recipe_scale_servings.py [--help] [options]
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
    factor=a.target_servings/a.base_servings; rows=[]
    for item in a.ingredients.split(","):
        name,amt=item.rsplit(":",1); rows.append(f"{name}: {float(amt)*factor:.2f}")
    return f"scale factor: {factor:.3f}\n" + "\n".join(rows)


def main():
    p = argparse.ArgumentParser(description='Scale recipe ingredient quantities to a new serving count')
    p.add_argument("--base-servings", type=int, default=4, help='Original servings')
    p.add_argument("--target-servings", type=int, default=7, help='Target servings')
    p.add_argument("--ingredients", type=str, default='flour g:500,milk ml:300,eggs:2,sugar g:80', help='name:amount pairs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
