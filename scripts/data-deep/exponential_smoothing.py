#!/usr/bin/env python3
# exponential_smoothing.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 exponential_smoothing.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Exponential smoothing forecast for a series.

Usage: python3 exponential_smoothing.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    xs=[float(x) for x in a.numbers.split(",")]; level=xs[0]; fitted=[level]
    for x in xs[1:]:
        level=a.alpha*x+(1-a.alpha)*level; fitted.append(round(level,2))
    return f"series: {xs}\nsmoothed: {fitted}\nnext_forecast: {level:.2f}"


def main():
    p = argparse.ArgumentParser(description='Exponential smoothing forecast for a series')
    p.add_argument("--numbers", type=str, default='100,108,105,112,118,115', help='Comma-separated numbers')
    p.add_argument("--alpha", type=float, default=0.4, help='Smoothing factor 0 to 1')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
