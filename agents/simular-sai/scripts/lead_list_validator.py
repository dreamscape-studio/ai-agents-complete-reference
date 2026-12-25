#!/usr/bin/env python3
"""Validate a lead CSV for missing fields and email shape.

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Validate a lead CSV for missing fields and email shape.')
    p.add_argument('csv_file')
    a = p.parse_args()
    import csv,re
    rows=list(csv.DictReader(open(a.csv_file,encoding='utf-8'))); bad=0
    for i,r in enumerate(rows,2):
        issues=[k for k,v in r.items() if not (v or '').strip()]
        email=r.get('email','')
        if email and not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$',email): issues.append('email-format')
        if issues: bad+=1; print(i,issues)
    print(f'Rows {len(rows)}; rows with issues {bad}')

if __name__ == "__main__":
    main()
