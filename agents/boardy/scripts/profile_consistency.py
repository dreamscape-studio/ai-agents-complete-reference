#!/usr/bin/env python3
"""Compare brief fields against profile fields in a JSON file.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Compare brief fields against profile fields in a JSON file.")
    p.add_argument("json_file");a=p.parse_args();d=json.load(open(a.json_file,encoding="utf-8"))
    for k in sorted(set(d.get("brief",{}))|set(d.get("profile",{}))):
        b=d.get("brief",{}).get(k);pr=d.get("profile",{}).get(k)
        print(k,"OK" if b==pr else f"MISMATCH brief={b!r} profile={pr!r}")

if __name__=="__main__":
    main()
