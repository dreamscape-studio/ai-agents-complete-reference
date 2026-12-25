#!/usr/bin/env python3
# insulation_heat_loss.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 insulation_heat_loss.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Heat loss through a wall from U-value.

Usage: python3 insulation_heat_loss.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    watts=a.area_m2*a.u_value*(a.inside_c-a.outside_c)
    return f"temperature_difference_k: {a.inside_c-a.outside_c:.0f}\nheat_loss_watts: {watts:.0f}\nkwh_per_day: {watts*24/1000:.1f}"


def main():
    p = argparse.ArgumentParser(description='Heat loss through a wall from U-value')
    p.add_argument("--area-m2", type=float, default=40, help='Wall area m2')
    p.add_argument("--u-value", type=float, default=0.35, help='U-value W per m2 K')
    p.add_argument("--inside-c", type=float, default=21, help='Inside temperature C')
    p.add_argument("--outside-c", type=float, default=2, help='Outside temperature C')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
