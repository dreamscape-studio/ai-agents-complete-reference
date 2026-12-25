#!/usr/bin/env python3
"""Generate a double opt-in introduction request message.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Generate a double opt-in introduction request message.")
    p.add_argument("--person-type",required=True);p.add_argument("--reason",required=True);a=p.parse_args()
    print(f"Would you be open to a 30-minute introduction? Reason: {a.reason}. No pressure at all; a no needs no explanation. Contact details are shared only if we both say yes. (Seeking: {a.person_type})")

if __name__=="__main__":
    main()
