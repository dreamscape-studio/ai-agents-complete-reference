#!/usr/bin/env python3
"""Fourier heat conduction through a flat wall layer

Usage: python3 heat_conduction_wall.py [--help] [options]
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
    q=a.conductivity*a.area*a.delta_t/a.thickness_m
    return f"heat flow W: {q:.4f}\nheat flux W/m^2: {q/a.area:.4f}\ndaily energy kWh: {q*24/1000:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Fourier heat conduction through a flat wall layer')
    p.add_argument("--conductivity", type=float, default=0.8, help='Thermal conductivity W/mK')
    p.add_argument("--area", type=float, default=12.0, help='Area m^2')
    p.add_argument("--thickness-m", type=float, default=0.25, help='Thickness m')
    p.add_argument("--delta-t", type=float, default=18.0, help='Temperature difference K')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
