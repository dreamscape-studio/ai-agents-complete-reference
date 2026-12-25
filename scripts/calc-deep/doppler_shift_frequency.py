#!/usr/bin/env python3
"""Doppler-shifted frequency for a moving source and observer

Usage: python3 doppler_shift_frequency.py [--help] [options]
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
    obs=a.frequency*(a.wave_speed+a.observer_speed)/(a.wave_speed-a.source_speed)
    return f"observed Hz: {obs:.4f}\nshift Hz: {obs-a.frequency:.4f}\nratio: {obs/a.frequency:.6f}" 


def main():
    p = argparse.ArgumentParser(description='Doppler-shifted frequency for a moving source and observer')
    p.add_argument("--frequency", type=float, default=440.0, help='Emitted frequency Hz')
    p.add_argument("--source-speed", type=float, default=20.0, help='Source speed toward observer m/s')
    p.add_argument("--observer-speed", type=float, default=0.0, help='Observer speed toward source m/s')
    p.add_argument("--wave-speed", type=float, default=343.0, help='Wave speed m/s')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
