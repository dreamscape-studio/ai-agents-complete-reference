#!/usr/bin/env python3
# race_finish_predictor.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 race_finish_predictor.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Predict a race time from another distance (Riegel formula).

Usage: python3 race_finish_predictor.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    pred=a.known_minutes*(a.target_km/a.known_km)**1.06
    h=int(pred//60); m=pred-h*60
    return f"predicted_minutes: {pred:.1f}\npredicted_time: {h}h {m:.0f}m\npredicted_pace_per_km_min: {pred/a.target_km:.2f}"


def main():
    p = argparse.ArgumentParser(description='Predict a race time from another distance (Riegel formula)')
    p.add_argument("--known-km", type=float, default=10, help='Known race distance km')
    p.add_argument("--known-minutes", type=float, default=50, help='Known race time minutes')
    p.add_argument("--target-km", type=float, default=21.1, help='Target distance km')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
