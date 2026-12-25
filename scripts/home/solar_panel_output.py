#!/usr/bin/env python3
# solar_panel_output.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 solar_panel_output.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Daily and annual output of a rooftop solar array.

Usage: python3 solar_panel_output.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    kw=a.panels*a.watts_each/1000; daily=kw*a.sun_hours*a.system_efficiency
    return f"array_kw: {kw:.2f}\nkwh_per_day: {daily:.1f}\nkwh_per_year: {daily*365:.0f}"


def main():
    p = argparse.ArgumentParser(description='Daily and annual output of a rooftop solar array')
    p.add_argument("--panels", type=int, default=12, help='Number of panels')
    p.add_argument("--watts-each", type=float, default=410, help='Watts per panel')
    p.add_argument("--sun-hours", type=float, default=5.2, help='Peak sun hours per day')
    p.add_argument("--system-efficiency", type=float, default=0.85, help='System efficiency 0-1')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
