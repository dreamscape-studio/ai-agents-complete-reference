#!/usr/bin/env python3
"""Preview duplicate keys in a CSV without modifying it.

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Preview duplicate keys in a CSV without modifying it.')
    p.add_argument('csv_file'); p.add_argument('--key',required=True)
    a = p.parse_args()
    import csv,collections
    rows=list(csv.DictReader(open(a.csv_file,encoding='utf-8'))); c=collections.Counter((r.get(a.key) or '').strip().lower() for r in rows)
    dup={k:v for k,v in c.items() if v>1 and k}
    print(f'Rows {len(rows)}; duplicate {a.key} values: {len(dup)}')
    for k,v in sorted(dup.items()): print(v,k)

if __name__ == "__main__":
    main()
