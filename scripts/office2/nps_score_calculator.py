#!/usr/bin/env python3
"""Net Promoter Score from promoter, passive and detractor counts

Usage: python3 nps_score_calculator.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    total=a.promoters+a.passives+a.detractors
    nps=(a.promoters-a.detractors)/total*100
    return f"responses: {total}\nNPS: {nps:.1f}\npromoter share: {a.promoters/total*100:.1f}%" 


def main():
    p = argparse.ArgumentParser(description='Net Promoter Score from promoter, passive and detractor counts')
    p.add_argument("--promoters", type=int, default=180, help='Promoters (9-10)')
    p.add_argument("--passives", type=int, default=70, help='Passives (7-8)')
    p.add_argument("--detractors", type=int, default=50, help='Detractors (0-6)')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
