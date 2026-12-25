#!/usr/bin/env python3
# pet_food_monthly.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 pet_food_monthly.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Monthly pet food amount and cost.

Usage: python3 pet_food_monthly.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    monthly_kg=a.grams_per_day*30/1000
    return f"food_kg_per_month: {monthly_kg:.1f}\nbags_per_month: {monthly_kg/a.bag_kg:.2f}\ncost_per_month: {monthly_kg/a.bag_kg*a.bag_price:.2f}\ndays_per_bag: {a.bag_kg*1000/a.grams_per_day:.0f}"


def main():
    p = argparse.ArgumentParser(description='Monthly pet food amount and cost')
    p.add_argument("--grams-per-day", type=float, default=320, help='Food grams per day')
    p.add_argument("--bag-kg", type=float, default=12, help='Bag size kg')
    p.add_argument("--bag-price", type=float, default=48, help='Bag price')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
