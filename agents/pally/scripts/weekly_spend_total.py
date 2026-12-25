#!/usr/bin/env python3
"""Pally reference helper: Total a CSV spend log (date,item,amount) and compare it with a monthly ceiling.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Total a CSV spend log (date,item,amount) and compare it with a monthly ceiling.")
    p.add_argument('csv_file');p.add_argument('--ceiling',type=float,required=True)
    a = p.parse_args()
    import csv;rows=list(csv.DictReader(open(a.csv_file)));total=sum(float(r['amount']) for r in rows);print(f'total={total:.2f} ceiling={a.ceiling:.2f} remaining={a.ceiling-total:.2f}')


if __name__ == "__main__":
    main()
