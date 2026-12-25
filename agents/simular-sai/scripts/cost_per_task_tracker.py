#!/usr/bin/env python3
"""Total and average cost from a CSV (columns: task,cost_usd).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Total and average cost from a CSV (columns: task,cost_usd).')
    p.add_argument('csv_file')
    a = p.parse_args()
    import csv
    rows=list(csv.DictReader(open(a.csv_file,encoding='utf-8'))); costs=[float(r['cost_usd']) for r in rows if r.get('cost_usd')]
    print(f'Tasks: {len(costs)}; total ${sum(costs):.2f}; avg ${sum(costs)/len(costs):.2f}; max ${max(costs):.2f}' if costs else 'No cost data')

if __name__ == "__main__":
    main()
