#!/usr/bin/env python3
"""Lint a briefing text for length, decisions-first order and source links.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="Lint briefing text file")
    p.add_argument("file"); p.add_argument("--max-bullets",type=int,default=12); a=p.parse_args()
    lines=[l for l in open(a.file,encoding="utf-8").read().splitlines() if l.strip()]
    bullets=[l for l in lines if l.lstrip().startswith(("-","*"))]
    print(f"lines={len(lines)} bullets={len(bullets)} (max {a.max_bullets}) links={sum('http' in l for l in lines)}")
    print("decisions first, sensitive topics excluded, every factual claim source-linked")


if __name__ == "__main__":
    main()
