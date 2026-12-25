#!/usr/bin/env python3
"""Audit a seats CSV (name,plan,last_active) for paid seats inactive over 30 days.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('csv_file')
    a = parser.parse_args()
    import csv,datetime;today=datetime.date.today();rows=list(csv.DictReader(open(a.csv_file)));[print(f"review seat {r.get('name')} last active {r.get('last_active')}") for r in rows if r.get('plan')!='viewer' and r.get('last_active') and (today-datetime.date.fromisoformat(r['last_active'])).days>30]

if __name__ == "__main__":
    main()
