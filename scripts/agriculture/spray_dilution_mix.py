#!/usr/bin/env python3
# spray_dilution_mix.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 spray_dilution_mix.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Concentrate and water for a spray tank mix.

Usage: python3 spray_dilution_mix.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    total_water=a.hectares*a.litres_per_ha; conc=total_water*a.dose_ml_per_litre/1000
    return f"total_spray_litres: {total_water:.0f}\ntank_fills: {total_water/a.tank_litres:.1f}\nconcentrate_litres: {conc:.2f}"


def main():
    p = argparse.ArgumentParser(description='Concentrate and water for a spray tank mix')
    p.add_argument("--tank-litres", type=float, default=400, help='Tank volume litres')
    p.add_argument("--dose-ml-per-litre", type=float, default=2.5, help='Dose ml per litre of water')
    p.add_argument("--hectares", type=float, default=6, help='Hectares to spray')
    p.add_argument("--litres-per-ha", type=float, default=200, help='Spray volume litres per ha')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
