#!/usr/bin/env python3
# lead_time_demand.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 lead_time_demand.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Expected and peak demand during supplier lead time.

Usage: python3 lead_time_demand.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    avg=a.daily_demand*a.lead_days; peak=avg*a.peak_factor
    return f"average_lead_time_demand: {avg:.0f}\npeak_lead_time_demand: {peak:.0f}\nbuffer_units: {peak-avg:.0f}"


def main():
    p = argparse.ArgumentParser(description='Expected and peak demand during supplier lead time')
    p.add_argument("--daily-demand", type=float, default=45, help='Average daily demand')
    p.add_argument("--peak-factor", type=float, default=1.4, help='Peak demand multiplier')
    p.add_argument("--lead-days", type=float, default=7, help='Lead time days')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
