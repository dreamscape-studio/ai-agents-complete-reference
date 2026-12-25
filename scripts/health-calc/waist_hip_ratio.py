#!/usr/bin/env python3
# waist_hip_ratio.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 waist_hip_ratio.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Waist-to-hip ratio with a plain guideline band.

Usage: python3 waist_hip_ratio.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    ratio=a.waist_cm/a.hip_cm; limit=0.90 if a.sex.lower().startswith("m") else 0.85
    band="within guideline" if ratio<limit else "above guideline"
    return f"waist_hip_ratio: {ratio:.2f}\nguideline_limit: {limit}\nband: {band}"


def main():
    p = argparse.ArgumentParser(description='Waist-to-hip ratio with a plain guideline band')
    p.add_argument("--waist-cm", type=float, default=88, help='Waist cm')
    p.add_argument("--hip-cm", type=float, default=100, help='Hip cm')
    p.add_argument("--sex", type=str, default='male', help='male or female')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
