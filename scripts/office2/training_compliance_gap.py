#!/usr/bin/env python3
"""Training compliance gap: staff still needing mandatory training

Usage: python3 training_compliance_gap.py [--help] [options]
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
    done=round(a.staff*a.completed_percent/100); left=a.staff-done
    return f"completed: {done}\nstill to train: {left}\ntraining hours remaining: {left*a.hours_each:.1f}" 


def main():
    p = argparse.ArgumentParser(description='Training compliance gap: staff still needing mandatory training')
    p.add_argument("--staff", type=int, default=240, help='Staff in scope')
    p.add_argument("--completed-percent", type=float, default=78.0, help='Completed percent')
    p.add_argument("--hours-each", type=float, default=2.5, help='Training hours per person')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
