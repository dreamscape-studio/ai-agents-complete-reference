#!/usr/bin/env python3
"""Circular-orbit velocity and period around a planet

Usage: python3 orbital_velocity_period.py [--help] [options]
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
    r=a.planet_radius_km+a.altitude_km; v=math.sqrt(a.mu/r)
    period=2*math.pi*math.sqrt(r**3/a.mu)
    return f"orbit radius km: {r:.2f}\nvelocity km/s: {v:.4f}\nperiod minutes: {period/60:.4f}\nescape velocity km/s: {v*math.sqrt(2):.4f}" 


def main():
    p = argparse.ArgumentParser(description='Circular-orbit velocity and period around a planet')
    p.add_argument("--altitude-km", type=float, default=400.0, help='Altitude above surface km')
    p.add_argument("--planet-radius-km", type=float, default=6371.0, help='Planet radius km')
    p.add_argument("--mu", type=float, default=398600.0, help='Gravitational parameter km^3/s^2')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
