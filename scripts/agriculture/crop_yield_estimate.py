#!/usr/bin/env python3
# crop_yield_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 crop_yield_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Yield estimate from plants, grains per plant and grain weight.

Usage: python3 crop_yield_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    g_per_m2=a.plants_per_m2*a.grains_per_plant*a.thousand_grain_weight_g/1000
    return f"yield_g_per_m2: {g_per_m2:.0f}\nyield_tonnes_per_ha: {g_per_m2/100:.2f}"


def main():
    p = argparse.ArgumentParser(description='Yield estimate from plants, grains per plant and grain weight')
    p.add_argument("--plants-per-m2", type=float, default=28, help='Plants per square metre')
    p.add_argument("--grains-per-plant", type=float, default=42, help='Grains per plant')
    p.add_argument("--thousand-grain-weight-g", type=float, default=40, help='Thousand grain weight grams')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
