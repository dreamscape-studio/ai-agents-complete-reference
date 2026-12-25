#!/usr/bin/env python3
"""Heating savings from lowering the thermostat setpoint

Usage: python3 thermostat_setback_savings.py [--help] [options]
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
    saving=a.annual_heating_cost*a.degrees_lower*a.percent_per_degree/100
    return f"estimated yearly saving: {saving:.2f}\nnew annual cost: {a.annual_heating_cost-saving:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Heating savings from lowering the thermostat setpoint')
    p.add_argument("--annual-heating-cost", type=float, default=1400.0, help='Annual heating cost')
    p.add_argument("--degrees-lower", type=float, default=2.0, help='Degrees lowered')
    p.add_argument("--percent-per-degree", type=float, default=6.0, help='Saving percent per degree')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
