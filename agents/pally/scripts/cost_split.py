#!/usr/bin/env python3
"""Pally reference helper: Split a group cost evenly, with remainder cents assigned to the first people so shares sum exactly.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Split a group cost evenly, with remainder cents assigned to the first people so shares sum exactly.")
    p.add_argument('--total',type=float,required=True);p.add_argument('--people',type=int,required=True)
    a = p.parse_args()
    cents=round(a.total*100);base,rem=divmod(cents,a.people);print([f'{(base+(1 if i<rem else 0))/100:.2f}' for i in range(a.people)])


if __name__ == "__main__":
    main()
