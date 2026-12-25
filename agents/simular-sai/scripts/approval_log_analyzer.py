#!/usr/bin/env python3
"""Summarise an approval log CSV (columns: decision,wait_minutes,action).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Summarise an approval log CSV (columns: decision,wait_minutes,action).')
    p.add_argument('csv_file')
    a = p.parse_args()
    import csv,collections
    rows=list(csv.DictReader(open(a.csv_file,encoding='utf-8'))); c=collections.Counter(r.get('decision','?') for r in rows)
    waits=[float(r['wait_minutes']) for r in rows if r.get('wait_minutes')]
    print('Decisions:',dict(c)); print(f'Items: {len(rows)}; avg wait: {sum(waits)/len(waits):.1f} min' if waits else 'No wait data')

if __name__ == "__main__":
    main()
