#!/usr/bin/env python3
# swim_pace_100m.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 swim_pace_100m.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Swim pace per 100 m and speed.

Usage: python3 swim_pace_100m.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    pace=a.minutes*60/(a.distance_m/100)
    return f"pace_per_100m_seconds: {pace:.0f}\nspeed_m_per_s: {a.distance_m/(a.minutes*60):.2f}"


def main():
    p = argparse.ArgumentParser(description='Swim pace per 100 m and speed')
    p.add_argument("--distance-m", type=float, default=1500, help='Distance metres')
    p.add_argument("--minutes", type=float, default=27, help='Time minutes')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
