#!/usr/bin/env python3
"""Count label names in a CSV export with a label column, to audit inbox categorisation.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('csv_file')
    a = parser.parse_args()
    import csv,collections;rows=list(csv.DictReader(open(a.csv_file)));c=collections.Counter(r.get('label','(none)') for r in rows);[print(f'{k}: {v}') for k,v in c.most_common()]

if __name__ == "__main__":
    main()
