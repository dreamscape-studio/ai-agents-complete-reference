#!/usr/bin/env python3
# compost_mix_ratio.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 compost_mix_ratio.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Carbon to nitrogen ratio of a two-material compost mix.

Usage: python3 compost_mix_ratio.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    # approximate nitrogen shares assuming similar carbon content per kg
    n_green=a.green_kg/a.green_cn; n_brown=a.brown_kg/a.brown_cn
    ratio=(a.green_kg+a.brown_kg)/(n_green+n_brown)
    return f"mix_cn_ratio_approx: {ratio:.1f}\ntarget_range: 25 to 35\nverdict: {'balanced' if 25<=ratio<=35 else 'adjust mix'}"


def main():
    p = argparse.ArgumentParser(description='Carbon to nitrogen ratio of a two-material compost mix')
    p.add_argument("--green-kg", type=float, default=30, help='Green material kg')
    p.add_argument("--green-cn", type=float, default=15, help='Green material C:N')
    p.add_argument("--brown-kg", type=float, default=20, help='Brown material kg')
    p.add_argument("--brown-cn", type=float, default=60, help='Brown material C:N')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
