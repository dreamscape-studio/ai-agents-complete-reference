#!/usr/bin/env python3
"""Moving boxes needed by room volume and box capacity

Usage: python3 moving_boxes_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    rows=[]; total=0
    for pair in a.rooms.split(","):
        room,vol=pair.split(":"); boxes=math.ceil(float(vol)/a.box_m3); total+=boxes
        rows.append(f"{room}: {boxes} boxes")
    return "\n".join(rows)+f"\ntotal boxes: {total}" 


def main():
    p = argparse.ArgumentParser(description='Moving boxes needed by room volume and box capacity')
    p.add_argument("--rooms", type=str, default='kitchen:1.8,bedroom:2.4,living:3.0,study:1.2', help='room:packed volume m3 pairs')
    p.add_argument("--box-m3", type=float, default=0.12, help='Volume per box m3')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
