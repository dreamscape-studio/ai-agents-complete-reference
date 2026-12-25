#!/usr/bin/env python3
# curtain_fabric_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 curtain_fabric_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Curtain fabric width and length with fullness.

Usage: python3 curtain_fabric_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    width=a.window_width_m*a.fullness; drops=math.ceil(width/a.fabric_width_m)
    return f"fabric_width_needed_m: {width:.1f}\ndrops: {drops}\ntotal_fabric_length_m: {drops*(a.drop_m+0.3):.1f}"


def main():
    p = argparse.ArgumentParser(description='Curtain fabric width and length with fullness')
    p.add_argument("--window-width-m", type=float, default=2.4, help='Window width m')
    p.add_argument("--drop-m", type=float, default=2.6, help='Curtain drop m')
    p.add_argument("--fullness", type=float, default=2.0, help='Fullness multiplier')
    p.add_argument("--fabric-width-m", type=float, default=1.4, help='Fabric roll width m')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
