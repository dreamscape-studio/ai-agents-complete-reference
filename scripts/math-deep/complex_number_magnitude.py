#!/usr/bin/env python3
# complex_number_magnitude.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 complex_number_magnitude.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Magnitude, angle and conjugate of a complex number.

Usage: python3 complex_number_magnitude.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    z=complex(a.real,a.imaginary)
    return f"number: {z}\nmagnitude: {abs(z):.3f}\nangle_degrees: {math.degrees(math.atan2(a.imaginary,a.real)):.1f}\nconjugate: {z.conjugate()}"


def main():
    p = argparse.ArgumentParser(description='Magnitude, angle and conjugate of a complex number')
    p.add_argument("--real", type=float, default=3, help='Real part')
    p.add_argument("--imaginary", type=float, default=4, help='Imaginary part')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
