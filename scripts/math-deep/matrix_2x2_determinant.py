#!/usr/bin/env python3
# matrix_2x2_determinant.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 matrix_2x2_determinant.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Determinant, trace and inverse of a 2x2 matrix.

Usage: python3 matrix_2x2_determinant.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    det=a.a11*a.a22-a.a12*a.a21
    inv=[[a.a22/det,-a.a12/det],[-a.a21/det,a.a11/det]] if det else None
    return f"determinant: {det}\ntrace: {a.a11+a.a22}\ninverse: {[[round(x,3) for x in row] for row in inv] if inv else 'none, singular'}"


def main():
    p = argparse.ArgumentParser(description='Determinant, trace and inverse of a 2x2 matrix')
    p.add_argument("--a11", type=float, default=4, help='Top left')
    p.add_argument("--a12", type=float, default=7, help='Top right')
    p.add_argument("--a21", type=float, default=2, help='Bottom left')
    p.add_argument("--a22", type=float, default=6, help='Bottom right')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
