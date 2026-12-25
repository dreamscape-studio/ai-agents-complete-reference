#!/usr/bin/env python3
"""Sort an approval queue CSV by risk then age (columns: item,risk,age_hours).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Sort an approval queue CSV by risk then age (columns: item,risk,age_hours).')
    p.add_argument('csv_file')
    a = p.parse_args()
    import csv
    rows=list(csv.DictReader(open(a.csv_file,encoding='utf-8')))
    rank={'high':0,'medium':1,'low':2}
    for r in sorted(rows,key=lambda r:(rank.get((r.get('risk') or '').lower(),3),-float(r.get('age_hours') or 0))): print(r.get('risk'),r.get('age_hours'),r.get('item'))

if __name__ == "__main__":
    main()
