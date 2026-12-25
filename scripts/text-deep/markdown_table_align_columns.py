#!/usr/bin/env python3
"""Align a pipe table's columns to equal widths

Usage: python3 markdown_table_align_columns.py [--help] [options]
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
    rows=[[c.strip() for c in r.split("|")] for r in a.rows.split(";")]
    widths=[max(len(r[k]) for r in rows) for k in range(len(rows[0]))]
    lines=[]
    for idx,r in enumerate(rows):
        lines.append("| "+" | ".join(r[k].ljust(widths[k]) for k in range(len(r)))+" |")
        if idx==0: lines.append("| "+" | ".join("-"*widths[k] for k in range(len(r)))+" |")
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description="Align a pipe table's columns to equal widths")
    p.add_argument("--rows", type=str, default='name|score;Ada|9;Grace|10', help='Rows separated by ; cells by |')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
