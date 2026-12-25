#!/usr/bin/env python3
# heart_rate_zones.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 heart_rate_zones.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Training heart-rate zones from maximum heart rate.

Usage: python3 heart_rate_zones.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    mx=220-a.age; reserve=mx-a.resting_hr; lines=[f"max_hr_estimate: {mx}"]
    for name,lo,hi in [("zone1",.5,.6),("zone2",.6,.7),("zone3",.7,.8),("zone4",.8,.9),("zone5",.9,1.0)]:
        lines.append(f"{name}_karvonen_bpm: {a.resting_hr+reserve*lo:.0f}-{a.resting_hr+reserve*hi:.0f}")
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description='Training heart-rate zones from maximum heart rate')
    p.add_argument("--age", type=int, default=30, help='Age in years')
    p.add_argument("--resting-hr", type=int, default=60, help='Resting heart rate')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
