#!/usr/bin/env python3
"""ABC classification of SKUs by annual consumption value

Usage: python3 abc_inventory_classification.py [--help] [options]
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
    items=sorted(((k,float(v)) for k,v in (x.split(":") for x in a.items.split(","))),key=lambda t:-t[1])
    total=sum(v for _,v in items); cum=0; rows=[]
    for sku,val in items:
        cum+=val; share=cum/total
        cls="A" if share<=0.8 else ("B" if share<=0.95 else "C")
        rows.append(f"{sku}: value {val:.2f} cumulative {share*100:.1f}% class {cls}")
    return "\n".join(rows)


def main():
    p = argparse.ArgumentParser(description='ABC classification of SKUs by annual consumption value')
    p.add_argument("--items", type=str, default='A1:9000,B2:6000,C3:3000,D4:1200,E5:500,F6:300', help='sku:annual value pairs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
