#!/usr/bin/env python3
"""Assign tasks round-robin to named machines, respecting trust-zone labels in a CSV (columns: task,zone).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Assign tasks round-robin to named machines, respecting trust-zone labels in a CSV (columns: task,zone).')
    p.add_argument('csv_file'); p.add_argument('--machines',required=True,help='comma-separated machine names')
    a = p.parse_args()
    import csv,collections
    machines=[m.strip() for m in a.machines.split(',') if m.strip()]; rows=list(csv.DictReader(open(a.csv_file,encoding='utf-8')))
    by_zone=collections.defaultdict(list)
    for r in rows: by_zone[r.get('zone','default')].append(r['task'])
    for i,(zone,tasks) in enumerate(sorted(by_zone.items())): print(machines[i%len(machines)],'| zone:',zone,'| tasks:',len(tasks))
    print('Keep one trust zone per machine; do not mix personal and finance sessions.')

if __name__ == "__main__":
    main()
