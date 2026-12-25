#!/usr/bin/env python3
# hotel_occupancy_revpar.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 hotel_occupancy_revpar.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Occupancy, ADR and RevPAR for a hotel night.

Usage: python3 hotel_occupancy_revpar.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    occ=a.rooms_sold/a.rooms_available*100; adr=a.room_revenue/a.rooms_sold; revpar=a.room_revenue/a.rooms_available
    return f"occupancy_percent: {occ:.1f}\nadr: {adr:.2f}\nrevpar: {revpar:.2f}"


def main():
    p = argparse.ArgumentParser(description='Occupancy, ADR and RevPAR for a hotel night')
    p.add_argument("--rooms-available", type=int, default=120, help='Rooms available')
    p.add_argument("--rooms-sold", type=int, default=94, help='Rooms sold')
    p.add_argument("--room-revenue", type=float, default=14100, help='Room revenue')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
