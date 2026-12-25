#!/usr/bin/env python3
"""Draft a first reply after a double opt-in introduction.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Draft a first reply after a double opt-in introduction.")
    p.add_argument("--name",required=True);p.add_argument("--topic",required=True);p.add_argument("--times",required=True);a=p.parse_args()
    print(f"Thanks for agreeing to connect, {a.name}, and thanks Boardy for the introduction. I would value your view on {a.topic}. Would {a.times} work for 30 minutes? If timing is bad, no pressure at all.")

if __name__=="__main__":
    main()
