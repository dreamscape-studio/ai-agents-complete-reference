#!/usr/bin/env python3
# pythagorean_hypotenuse.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 pythagorean_hypotenuse.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Hypotenuse and angles of a right triangle.

Usage: python3 pythagorean_hypotenuse.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    hyp=math.hypot(a.side_a,a.side_b)
    return f"hypotenuse: {hyp:.3f}\nangle_opposite_a_degrees: {math.degrees(math.atan2(a.side_a,a.side_b)):.1f}\narea: {a.side_a*a.side_b/2:.2f}\nperimeter: {a.side_a+a.side_b+hyp:.2f}"


def main():
    p = argparse.ArgumentParser(description='Hypotenuse and angles of a right triangle')
    p.add_argument("--side-a", type=float, default=6, help='Side a')
    p.add_argument("--side-b", type=float, default=8, help='Side b')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
