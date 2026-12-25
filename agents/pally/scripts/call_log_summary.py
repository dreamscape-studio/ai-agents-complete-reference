#!/usr/bin/env python3
"""Pally reference helper: Summarise a CSV call log with columns date,business,outcome,reference; counts outcomes and lists missing references.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Summarise a CSV call log with columns date,business,outcome,reference; counts outcomes and lists missing references.")
    p.add_argument('csv_file')
    a = p.parse_args()
    import csv,collections;rows=list(csv.DictReader(open(a.csv_file)));print('calls',len(rows));print(collections.Counter(r.get('outcome','') for r in rows));print('missing reference',[r.get('business') for r in rows if not r.get('reference')])


if __name__ == "__main__":
    main()
