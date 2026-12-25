#!/usr/bin/env python3
# overtime_pay.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 overtime_pay.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Gross pay with overtime at a multiplier.

Usage: python3 overtime_pay.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    reg=a.hourly_rate*a.regular_hours; ot=a.hourly_rate*a.multiplier*a.overtime_hours
    return f"regular_pay: {reg:.2f}\novertime_pay: {ot:.2f}\ntotal_pay: {reg+ot:.2f}\neffective_hourly: {(reg+ot)/(a.regular_hours+a.overtime_hours):.2f}"


def main():
    p = argparse.ArgumentParser(description='Gross pay with overtime at a multiplier')
    p.add_argument("--hourly-rate", type=float, default=20, help='Hourly rate')
    p.add_argument("--regular-hours", type=float, default=40, help='Regular hours')
    p.add_argument("--overtime-hours", type=float, default=6, help='Overtime hours')
    p.add_argument("--multiplier", type=float, default=1.5, help='Overtime multiplier')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
