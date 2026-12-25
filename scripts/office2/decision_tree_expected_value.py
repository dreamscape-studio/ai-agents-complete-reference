#!/usr/bin/env python3
"""Expected value of two options with success probabilities and payoffs

Usage: python3 decision_tree_expected_value.py [--help] [options]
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
    eva=a.a_prob*a.a_gain+(1-a.a_prob)*a.a_loss
    evb=a.b_prob*a.b_gain+(1-a.b_prob)*a.b_loss
    return f"EV option A: {eva:.2f}\nEV option B: {evb:.2f}\nbetter by EV: {'A' if eva>evb else 'B'}" 


def main():
    p = argparse.ArgumentParser(description='Expected value of two options with success probabilities and payoffs')
    p.add_argument("--a-prob", type=float, default=0.7, help='Option A success probability')
    p.add_argument("--a-gain", type=float, default=100000.0, help='Option A gain if success')
    p.add_argument("--a-loss", type=float, default=-20000.0, help='Option A result if failure')
    p.add_argument("--b-prob", type=float, default=0.9, help='Option B success probability')
    p.add_argument("--b-gain", type=float, default=60000.0, help='Option B gain')
    p.add_argument("--b-loss", type=float, default=-5000.0, help='Option B failure result')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
