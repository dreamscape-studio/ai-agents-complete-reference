#!/usr/bin/env python3
"""Meal-prep portions and freezer space for batch cooking

Usage: python3 freezer_meal_prep_portions.py [--help] [options]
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
    portions=int(a.batch_kg*1000//a.portion_g)
    return f"full portions: {portions}\nfreezer space litres: {portions*a.container_litres:.2f}\nleftover grams: {a.batch_kg*1000-portions*a.portion_g:.0f}" 


def main():
    p = argparse.ArgumentParser(description='Meal-prep portions and freezer space for batch cooking')
    p.add_argument("--batch-kg", type=float, default=4.5, help='Cooked batch kg')
    p.add_argument("--portion-g", type=float, default=350.0, help='Portion grams')
    p.add_argument("--container-litres", type=float, default=0.6, help='Container volume litres')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
