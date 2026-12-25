#!/usr/bin/env python3
"""Check consent readiness answers (yes/no) and report blockers.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Check consent readiness answers (yes/no) and report blockers.")
    p.add_argument("--answers",required=True,help="comma list, e.g. yes,yes,no,yes");a=p.parse_args()
    items=["easy-no stated","contact sharing understood","no list/sequence planned","conflicts disclosed"]
    ans=[x.strip().lower() for x in a.answers.split(",")]
    blockers=[items[i] for i,v in enumerate(ans[:4]) if v!="yes"]
    print("READY" if not blockers else "BLOCKED: "+", ".join(blockers))

if __name__=="__main__":
    main()
