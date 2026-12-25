#!/usr/bin/env python3
# livestock_feed_daily.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 livestock_feed_daily.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Daily and monthly feed for a herd.

Usage: python3 livestock_feed_daily.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    daily=a.animals*a.kg_per_animal_day
    return f"feed_kg_per_day: {daily:.0f}\nfeed_tonnes_per_month: {daily*30/1000:.1f}\ncost_per_day: {daily*a.price_per_kg:.2f}\ncost_per_month: {daily*30*a.price_per_kg:.2f}"


def main():
    p = argparse.ArgumentParser(description='Daily and monthly feed for a herd')
    p.add_argument("--animals", type=int, default=60, help='Number of animals')
    p.add_argument("--kg-per-animal-day", type=float, default=12, help='Feed kg per animal per day')
    p.add_argument("--price-per-kg", type=float, default=0.35, help='Feed price per kg')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
