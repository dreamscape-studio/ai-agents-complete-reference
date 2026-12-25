#!/usr/bin/env python3
"""Convert spherical coordinates to Cartesian and back

Usage: python3 spherical_cartesian_convert.py [--help] [options]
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
    th=math.radians(a.theta_deg); ph=math.radians(a.phi_deg)
    x=a.radius*math.sin(th)*math.cos(ph); y=a.radius*math.sin(th)*math.sin(ph); z=a.radius*math.cos(th)
    return f"x: {x:.6f}\ny: {y:.6f}\nz: {z:.6f}\ncheck radius: {math.sqrt(x*x+y*y+z*z):.6f}" 


def main():
    p = argparse.ArgumentParser(description='Convert spherical coordinates to Cartesian and back')
    p.add_argument("--radius", type=float, default=10.0, help='Radius')
    p.add_argument("--theta-deg", type=float, default=45.0, help='Polar angle from z axis, degrees')
    p.add_argument("--phi-deg", type=float, default=30.0, help='Azimuth in xy plane, degrees')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
