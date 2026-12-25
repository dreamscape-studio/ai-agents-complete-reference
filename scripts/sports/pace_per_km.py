#!/usr/bin/env python3
# pace_per_km.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 pace_per_km.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Running pace and speed from distance and time.

Usage: python3 pace_per_km.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    pace=a.minutes/a.distance_km; whole=int(pace); secs=int(round((pace-whole)*60))
    return f"pace_per_km: {whole}:{secs:02d}\nspeed_kmh: {a.distance_km/(a.minutes/60):.2f}"


def main():
    p = argparse.ArgumentParser(description='Running pace and speed from distance and time')
    p.add_argument("--distance-km", type=float, default=10, help='Distance km')
    p.add_argument("--minutes", type=float, default=52, help='Time minutes')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
