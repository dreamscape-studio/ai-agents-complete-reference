#!/usr/bin/env python3
"""Projectile range, peak height and flight time with launch angle

Usage: python3 projectile_range_height.py [--help] [options]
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
    th=math.radians(a.angle_deg); vx=a.speed*math.cos(th); vy=a.speed*math.sin(th)
    t=2*vy/a.gravity
    return f"flight time s: {t:.4f}\nrange m: {vx*t:.4f}\npeak height m: {vy*vy/(2*a.gravity):.4f}" 


def main():
    p = argparse.ArgumentParser(description='Projectile range, peak height and flight time with launch angle')
    p.add_argument("--speed", type=float, default=30.0, help='Launch speed m/s')
    p.add_argument("--angle-deg", type=float, default=45.0, help='Launch angle degrees')
    p.add_argument("--gravity", type=float, default=9.81, help='Gravity m/s^2')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
