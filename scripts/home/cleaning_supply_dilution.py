#!/usr/bin/env python3
# cleaning_supply_dilution.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 cleaning_supply_dilution.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Concentrate amount for a diluted cleaning solution.

Usage: python3 cleaning_supply_dilution.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    conc=a.solution_litres*1000/(a.ratio+1)
    return f"concentrate_ml: {conc:.0f}\nwater_ml: {a.solution_litres*1000-conc:.0f}"


def main():
    p = argparse.ArgumentParser(description='Concentrate amount for a diluted cleaning solution')
    p.add_argument("--solution-litres", type=float, default=5, help='Final solution litres')
    p.add_argument("--ratio", type=float, default=20, help='Dilution ratio, 1 part to this many water')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
