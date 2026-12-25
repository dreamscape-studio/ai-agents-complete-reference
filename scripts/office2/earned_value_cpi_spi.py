#!/usr/bin/env python3
"""Earned value CPI, SPI and estimate at completion

Usage: python3 earned_value_cpi_spi.py [--help] [options]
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
    cpi=a.earned_value/a.actual_cost; spi=a.earned_value/a.planned_value
    eac=a.budget_total/cpi
    return f"CPI: {cpi:.4f} ({'over budget' if cpi<1 else 'under budget'})\nSPI: {spi:.4f} ({'behind schedule' if spi<1 else 'ahead'})\nEAC: {eac:.2f}\nvariance at completion: {a.budget_total-eac:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Earned value CPI, SPI and estimate at completion')
    p.add_argument("--planned-value", type=float, default=80000.0, help='Planned value')
    p.add_argument("--earned-value", type=float, default=72000.0, help='Earned value')
    p.add_argument("--actual-cost", type=float, default=90000.0, help='Actual cost')
    p.add_argument("--budget-total", type=float, default=200000.0, help='Total budget BAC')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
