#!/usr/bin/env python3
"""Check an email draft for placeholders, length and risky promises.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="Check a draft text file before approving a Townie send")
    p.add_argument("file"); p.add_argument("--max-words",type=int,default=250); a=p.parse_args()
    text=open(a.file,encoding="utf-8").read(); words=len(text.split())
    flags=[w for w in ["[","]","TODO","guarantee","asap","password","one-time code"] if w.lower() in text.lower()]
    print(f"words={words} (max {a.max_words}) flags={flags or 'none'}")
    print("approve only the exact text; changed recipient/amount/time needs fresh approval")


if __name__ == "__main__":
    main()
