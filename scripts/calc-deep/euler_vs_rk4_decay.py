#!/usr/bin/env python3
"""Compare Euler and RK4 steps for dy/dt=-y against the exact decay

Usage: python3 euler_vs_rk4_decay.py [--help] [options]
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
    ye=yr=1.0; h=a.step
    for _ in range(a.steps):
        ye+=h*(-ye)
        k1=-yr; k2=-(yr+h*k1/2); k3=-(yr+h*k2/2); k4=-(yr+h*k3)
        yr+=h*(k1+2*k2+2*k3+k4)/6
    exact=math.exp(-h*a.steps)
    return f"t: {h*a.steps}\nEuler: {ye:.8f} error {abs(ye-exact):.3e}\nRK4: {yr:.8f} error {abs(yr-exact):.3e}\nexact: {exact:.8f}" 


def main():
    p = argparse.ArgumentParser(description='Compare Euler and RK4 steps for dy/dt=-y against the exact decay')
    p.add_argument("--step", type=float, default=0.5, help='Step size h')
    p.add_argument("--steps", type=int, default=4, help='Number of steps')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
