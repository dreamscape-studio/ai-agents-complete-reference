#!/usr/bin/env python3
"""Bucket unpaid invoices by age from a CSV (columns: invoice,amount,due_date).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Bucket unpaid invoices by age from a CSV (columns: invoice,amount,due_date).')
    p.add_argument('csv_file'); p.add_argument('--today',default=None)
    a = p.parse_args()
    import csv,datetime as dt,collections
    today=dt.date.fromisoformat(a.today) if a.today else dt.date.today(); buckets=collections.Counter(); sums=collections.Counter()
    for r in csv.DictReader(open(a.csv_file,encoding='utf-8')):
        days=(today-dt.date.fromisoformat(r['due_date'])).days; b='current' if days<=0 else '1-30' if days<=30 else '31-60' if days<=60 else '60+'
        buckets[b]+=1; sums[b]+=float(r.get('amount') or 0)
    for b in ['current','1-30','31-60','60+']: print(b,buckets[b],f"${sums[b]:.2f}")

if __name__ == "__main__":
    main()
