#!/usr/bin/env python3
"""Parse CSV text and summarise a numeric column

Usage: python3 csv_column_statistics.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    import csv,io
    rows=list(csv.DictReader(io.StringIO(a.csv.replace("\\n","\n"))))
    vals=[float(r[a.column]) for r in rows]
    return (f"rows: {len(rows)}\ncolumn {a.column}: min={min(vals)} max={max(vals)} "
            f"mean={statistics.mean(vals):.4f} median={statistics.median(vals)} sum={sum(vals)}")


def main():
    p = argparse.ArgumentParser(description='Parse CSV text and summarise a numeric column')
    p.add_argument("--csv", type=str, default='name,score\\nAda,9\\nGrace,10\\nAlan,7', help='CSV text with header')
    p.add_argument("--column", type=str, default='score', help='Numeric column')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
