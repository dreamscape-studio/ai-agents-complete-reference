#!/usr/bin/env python3
"""Summarise a run-history CSV (columns: status,credits).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Summarise a run-history CSV (columns: status,credits).')
    p.add_argument('csv_file')
    a = p.parse_args()
    import csv,collections
    rows=list(csv.DictReader(open(a.csv_file,encoding='utf-8'))); c=collections.Counter(r.get('status','?') for r in rows)
    cr=[float(r['credits']) for r in rows if r.get('credits')]
    print('Statuses:',dict(c)); print(f'Runs: {len(rows)}; credits total {sum(cr):,.0f}, avg/run {sum(cr)/len(cr):,.0f}' if cr else 'No credit data')

if __name__ == "__main__":
    main()
