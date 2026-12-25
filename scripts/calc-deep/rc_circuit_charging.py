#!/usr/bin/env python3
"""RC circuit charging voltage over time and time constant

Usage: python3 rc_circuit_charging.py [--help] [options]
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
    tau=a.resistance*a.capacitance_uf*1e-6
    v=a.supply*(1-math.exp(-a.seconds/tau))
    return f"time constant s: {tau:.6f}\ncapacitor voltage: {v:.4f} V ({v/a.supply*100:.2f}% charged)\ntime to 99%: {-tau*math.log(0.01):.6f} s" 


def main():
    p = argparse.ArgumentParser(description='RC circuit charging voltage over time and time constant')
    p.add_argument("--resistance", type=float, default=1000.0, help='Resistance ohms')
    p.add_argument("--capacitance-uf", type=float, default=470.0, help='Capacitance microfarads')
    p.add_argument("--supply", type=float, default=5.0, help='Supply volts')
    p.add_argument("--seconds", type=float, default=0.5, help='Elapsed seconds')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
