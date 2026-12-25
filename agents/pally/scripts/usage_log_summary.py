#!/usr/bin/env python3
"""Pally reference helper: Summarise a CSV usage log (date,tasks) to measure your workload against Pally's unpublished limit.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Summarise a CSV usage log (date,tasks) to measure your workload against Pally's unpublished limit.")
    p.add_argument('csv_file')
    a = p.parse_args()
    import csv;rows=list(csv.DictReader(open(a.csv_file)));vals=[int(r['tasks']) for r in rows];print(f'days={len(vals)} total={sum(vals)} max/day={max(vals) if vals else 0} mean/day={(sum(vals)/len(vals) if vals else 0):.1f}')


if __name__ == "__main__":
    main()
