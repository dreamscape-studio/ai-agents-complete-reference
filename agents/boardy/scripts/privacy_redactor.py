#!/usr/bin/env python3
"""Redact emails and phone-like numbers from a text file to stdout.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Redact emails and phone-like numbers from a text file to stdout.")
    p.add_argument("file");a=p.parse_args();text=open(a.file,encoding="utf-8").read()
    text=re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+","[email]",text)
    text=re.sub(r"\+?\d[\d \-()]{7,}\d","[phone]",text)
    print(text)

if __name__=="__main__":
    main()
