#!/usr/bin/env python3
"""Generate a polite decline message for a proposed match.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Generate a polite decline message for a proposed match.")
    p.add_argument("--reason",required=True);p.add_argument("--criteria",default="");a=p.parse_args()
    print(f"Thanks for suggesting them. Not the right fit right now because {a.reason}. Please pass on my thanks and keep my contact details private. Updated criteria: {a.criteria}")

if __name__=="__main__":
    main()
