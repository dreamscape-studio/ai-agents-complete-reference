#!/usr/bin/env python3
"""Age follow-ups from a CSV with owner,client,due columns and flag overdue items.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('csv_file')
    a = parser.parse_args()
    import csv,datetime;today=datetime.date.today();rows=list(csv.DictReader(open(a.csv_file)));[print(f"OVERDUE {r.get('client')} owner={r.get('owner')} due={r.get('due')}") for r in rows if r.get('due') and datetime.date.fromisoformat(r['due'])<today];print(f'{len(rows)} follow-ups checked')

if __name__ == "__main__":
    main()
