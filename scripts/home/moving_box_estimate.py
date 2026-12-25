#!/usr/bin/env python3
# moving_box_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 moving_box_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Moving boxes needed by home size.

Usage: python3 moving_box_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    total=math.ceil(a.rooms*a.boxes_per_room)
    return f"boxes_total: {total}\nfragile_boxes: {math.ceil(total*a.fragile_percent/100)}\nstandard_boxes: {total-math.ceil(total*a.fragile_percent/100)}"


def main():
    p = argparse.ArgumentParser(description='Moving boxes needed by home size')
    p.add_argument("--rooms", type=int, default=4, help='Rooms')
    p.add_argument("--boxes-per-room", type=float, default=12, help='Boxes per room')
    p.add_argument("--fragile-percent", type=float, default=25, help='Fragile share percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
