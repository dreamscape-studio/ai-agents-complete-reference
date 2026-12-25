#!/usr/bin/env python3
# sleep_cycles.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 sleep_cycles.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Bedtime that aligns with 90-minute sleep cycles.

Usage: python3 sleep_cycles.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    minutes=a.cycles*90+15; bed=(a.wake_hour*60-minutes)%(24*60)
    return f"sleep_hours_including_fall_asleep: {minutes/60:.2f}\nsuggested_bedtime: {int(bed//60):02d}:{int(bed%60):02d}"


def main():
    p = argparse.ArgumentParser(description='Bedtime that aligns with 90-minute sleep cycles')
    p.add_argument("--wake-hour", type=float, default=7, help='Wake-up hour, 24h decimal')
    p.add_argument("--cycles", type=int, default=5, help='Sleep cycles wanted')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
