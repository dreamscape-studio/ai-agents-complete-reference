#!/usr/bin/env python3
"""Curtain fabric needed with fullness, hem and pattern repeat

Usage: python3 curtain_fabric_length.py [--help] [options]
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
    width_needed=a.track_width_m*a.fullness
    drops=math.ceil(width_needed/a.fabric_width_m)
    length=drops*(a.drop_m+0.3)
    return f"fabric width needed: {width_needed:.2f} m\ndrops: {drops}\ntotal fabric length: {length:.2f} m" 


def main():
    p = argparse.ArgumentParser(description='Curtain fabric needed with fullness, hem and pattern repeat')
    p.add_argument("--track-width-m", type=float, default=2.4, help='Track width m')
    p.add_argument("--drop-m", type=float, default=2.2, help='Curtain drop m')
    p.add_argument("--fullness", type=float, default=2.0, help='Fullness factor')
    p.add_argument("--fabric-width-m", type=float, default=1.4, help='Fabric width m')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
