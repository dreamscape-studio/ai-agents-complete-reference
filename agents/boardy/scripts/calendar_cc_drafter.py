#!/usr/bin/env python3
"""Draft a disclosed CC-scheduling email note.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Draft a disclosed CC-scheduling email note.")
    p.add_argument("--names",required=True);a=p.parse_args()
    print(f"Hi {a.names}, copying Boardy (an AI scheduler) to find a time that works for everyone and send the invite. Shout if you would rather schedule directly instead.")

if __name__=="__main__":
    main()
