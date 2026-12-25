#!/usr/bin/env python3
# guest_satisfaction_nps.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 guest_satisfaction_nps.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Net promoter score from survey counts.

Usage: python3 guest_satisfaction_nps.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    total=a.promoters+a.passives+a.detractors
    nps=(a.promoters-a.detractors)/total*100
    return f"responses: {total}\nnps: {nps:.0f}\npromoter_percent: {a.promoters/total*100:.1f}"


def main():
    p = argparse.ArgumentParser(description='Net promoter score from survey counts')
    p.add_argument("--promoters", type=int, default=210, help='Promoters scoring 9-10')
    p.add_argument("--passives", type=int, default=70, help='Passives scoring 7-8')
    p.add_argument("--detractors", type=int, default=35, help='Detractors scoring 0-6')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
