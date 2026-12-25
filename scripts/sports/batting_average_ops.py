#!/usr/bin/env python3
# batting_average_ops.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 batting_average_ops.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Batting average, on-base and slugging summary.

Usage: python3 batting_average_ops.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    avg=a.hits/a.at_bats; obp=(a.hits+a.walks)/(a.at_bats+a.walks); slg=a.total_bases/a.at_bats
    return f"batting_average: {avg:.3f}\non_base_percent: {obp:.3f}\nslugging: {slg:.3f}\nops: {obp+slg:.3f}"


def main():
    p = argparse.ArgumentParser(description='Batting average, on-base and slugging summary')
    p.add_argument("--hits", type=int, default=145, help='Hits')
    p.add_argument("--at-bats", type=int, default=500, help='At bats')
    p.add_argument("--walks", type=int, default=55, help='Walks')
    p.add_argument("--total-bases", type=int, default=240, help='Total bases')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
