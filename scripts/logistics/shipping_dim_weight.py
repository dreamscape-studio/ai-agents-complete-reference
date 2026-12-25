#!/usr/bin/env python3
# shipping_dim_weight.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 shipping_dim_weight.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Dimensional weight and billable weight for a parcel.

Usage: python3 shipping_dim_weight.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    dim=a.length_cm*a.width_cm*a.height_cm/a.divisor
    return f"dimensional_weight_kg: {dim:.2f}\nactual_weight_kg: {a.actual_kg:.2f}\nbillable_weight_kg: {max(dim,a.actual_kg):.2f}"


def main():
    p = argparse.ArgumentParser(description='Dimensional weight and billable weight for a parcel')
    p.add_argument("--length-cm", type=float, default=60, help='Length cm')
    p.add_argument("--width-cm", type=float, default=40, help='Width cm')
    p.add_argument("--height-cm", type=float, default=30, help='Height cm')
    p.add_argument("--actual-kg", type=float, default=8, help='Actual weight kg')
    p.add_argument("--divisor", type=float, default=5000, help='Carrier divisor')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
