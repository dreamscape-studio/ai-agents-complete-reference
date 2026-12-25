#!/usr/bin/env python3
# deep_work_blocks.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 deep_work_blocks.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Deep-work blocks that fit a focused day.

Usage: python3 deep_work_blocks.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    blocks=math.floor((a.available_hours*60+a.break_minutes)/(a.block_minutes+a.break_minutes))
    focus=blocks*a.block_minutes/60
    return f"blocks: {blocks}\nfocus_hours: {focus:.1f}\nbreak_hours: {blocks*a.break_minutes/60:.1f}"


def main():
    p = argparse.ArgumentParser(description='Deep-work blocks that fit a focused day')
    p.add_argument("--available-hours", type=float, default=6, help='Focused hours available')
    p.add_argument("--block-minutes", type=float, default=90, help='Block length minutes')
    p.add_argument("--break-minutes", type=float, default=20, help='Break between blocks')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
