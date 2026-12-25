#!/usr/bin/env python3
"""Find duplicate subject lines in a CSV export with a subject column.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('csv_file')
    a = parser.parse_args()
    import csv,collections;rows=list(csv.DictReader(open(a.csv_file)));c=collections.Counter(r.get('subject','') for r in rows);d=[s for s,n in c.items() if n>1];print('\n'.join(d) or 'no duplicate subjects')

if __name__ == "__main__":
    main()
