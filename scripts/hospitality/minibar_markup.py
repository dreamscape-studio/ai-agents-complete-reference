#!/usr/bin/env python3
# minibar_markup.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 minibar_markup.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Minibar item markup and margin.

Usage: python3 minibar_markup.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    return f"markup_multiple: {a.price/a.cost:.1f}x\ngross_margin_percent: {(a.price-a.cost)/a.price*100:.1f}\nprofit_per_item: {a.price-a.cost:.2f}"


def main():
    p = argparse.ArgumentParser(description='Minibar item markup and margin')
    p.add_argument("--cost", type=float, default=1.1, help='Item cost')
    p.add_argument("--price", type=float, default=5.5, help='Minibar price')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
