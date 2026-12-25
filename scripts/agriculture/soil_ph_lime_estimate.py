#!/usr/bin/env python3
# soil_ph_lime_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 soil_ph_lime_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Rough lime requirement to raise soil pH.

Usage: python3 soil_ph_lime_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    per_ha=max(0.0,(a.target_ph-a.current_ph))*a.tonnes_per_ph_unit
    return f"lime_tonnes_per_ha: {per_ha:.1f}\ntotal_lime_tonnes: {per_ha*a.hectares:.1f}\nnote: rough estimate; confirm with a soil test"


def main():
    p = argparse.ArgumentParser(description='Rough lime requirement to raise soil pH')
    p.add_argument("--current-ph", type=float, default=5.4, help='Current soil pH')
    p.add_argument("--target-ph", type=float, default=6.5, help='Target pH')
    p.add_argument("--hectares", type=float, default=8, help='Hectares')
    p.add_argument("--tonnes-per-ph-unit", type=float, default=2.0, help='Tonnes lime per ha per pH unit')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
