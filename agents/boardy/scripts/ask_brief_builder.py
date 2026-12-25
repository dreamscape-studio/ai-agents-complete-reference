#!/usr/bin/env python3
"""Build a Boardy ask brief in Markdown from command-line fields.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Build a Boardy ask brief in Markdown from command-line fields.")
    p.add_argument("--name",required=True);p.add_argument("--role",required=True)
    p.add_argument("--need",required=True);p.add_argument("--fit",default="")
    p.add_argument("--not-fit",default="");p.add_argument("--private",default="")
    a=p.parse_args()
    print(f"# Ask brief for {a.name}\n\nRole: {a.role}\nNeed: {a.need}\nFit: {a.fit}\nNot a fit: {a.not_fit}\nKeep private: {a.private}\n\nPlease only introduce us if they opt in; a no is completely fine.")

if __name__=="__main__":
    main()
