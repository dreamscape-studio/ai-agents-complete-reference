#!/usr/bin/env python3
"""Check a consent log CSV (client,consent) for clients without recorded notetaker consent.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('csv_file')
    a = parser.parse_args()
    import csv;rows=list(csv.DictReader(open(a.csv_file)));missing=[r['client'] for r in rows if r.get('consent','').lower() not in ('yes','declined')];print('no consent record:',missing or 'none')

if __name__ == "__main__":
    main()
