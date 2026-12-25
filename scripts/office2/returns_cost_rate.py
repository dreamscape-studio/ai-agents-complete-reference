#!/usr/bin/env python3
"""Cost of returns from return rate, handling and resale recovery

Usage: python3 returns_cost_rate.py [--help] [options]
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
    returns=a.orders*a.return_percent/100
    loss_per=a.handling_cost+a.item_value*(1-a.recovery_percent/100)
    return f"returns: {returns:.0f}\nloss per return: {loss_per:.2f}\ntotal return cost: {returns*loss_per:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Cost of returns from return rate, handling and resale recovery')
    p.add_argument("--orders", type=int, default=2000, help='Orders shipped')
    p.add_argument("--return-percent", type=float, default=12.0, help='Return rate percent')
    p.add_argument("--handling-cost", type=float, default=7.5, help='Handling cost per return')
    p.add_argument("--item-value", type=float, default=60.0, help='Item value')
    p.add_argument("--recovery-percent", type=float, default=70.0, help='Value recovered on resale percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
