#!/usr/bin/env python3
"""Lever balance: counterweight mass and torque on each side

Usage: python3 torque_lever_balance.py [--help] [options]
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
    effort=a.load_kg*a.load_arm_m/a.effort_arm_m; torque=a.load_kg*9.81*a.load_arm_m
    return f"effort mass kg: {effort:.4f}\ntorque N m: {torque:.4f}\nmechanical advantage: {a.effort_arm_m/a.load_arm_m:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Lever balance: counterweight mass and torque on each side')
    p.add_argument("--load-kg", type=float, default=60.0, help='Load mass kg')
    p.add_argument("--load-arm-m", type=float, default=0.8, help='Load arm m')
    p.add_argument("--effort-arm-m", type=float, default=2.4, help='Effort arm m')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
