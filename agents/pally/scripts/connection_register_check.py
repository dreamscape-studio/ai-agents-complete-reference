#!/usr/bin/env python3
"""Pally reference helper: Check a CSV connection register (account,connected,scope,revoke) for rows missing a revocation path or scope.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Check a CSV connection register (account,connected,scope,revoke) for rows missing a revocation path or scope.")
    p.add_argument('csv_file')
    a = p.parse_args()
    import csv;rows=list(csv.DictReader(open(a.csv_file)));bad=[r.get('account') for r in rows if not r.get('revoke') or not r.get('scope')];print(f'connections={len(rows)} incomplete={bad}')


if __name__ == "__main__":
    main()
