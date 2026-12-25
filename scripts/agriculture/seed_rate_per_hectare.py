#!/usr/bin/env python3
# seed_rate_per_hectare.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 seed_rate_per_hectare.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Seed needed for a field at a target plant population.

Usage: python3 seed_rate_per_hectare.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    seeds_per_ha=a.plants_per_m2*10000/a.germination
    kg_per_ha=seeds_per_ha*a.thousand_seed_weight_g/1000000
    return f"seed_rate_kg_per_ha: {kg_per_ha:.1f}\ntotal_seed_kg: {kg_per_ha*a.hectares:.1f}"


def main():
    p = argparse.ArgumentParser(description='Seed needed for a field at a target plant population')
    p.add_argument("--hectares", type=float, default=12, help='Field hectares')
    p.add_argument("--plants-per-m2", type=float, default=30, help='Target plants per square metre')
    p.add_argument("--thousand-seed-weight-g", type=float, default=45, help='Thousand seed weight grams')
    p.add_argument("--germination", type=float, default=0.9, help='Germination rate 0 to 1')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
