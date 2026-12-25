#!/usr/bin/env python3
"""Check a Space roster CSV (space,member,role) for spaces without an owner.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('csv_file')
    a = parser.parse_args()
    import csv,collections;rows=list(csv.DictReader(open(a.csv_file)));owners={r['space'] for r in rows if r.get('role')=='owner'};spaces={r['space'] for r in rows};print('spaces without owner:',sorted(spaces-owners) or 'none')

if __name__ == "__main__":
    main()
