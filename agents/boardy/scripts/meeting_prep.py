#!/usr/bin/env python3
"""Generate a 30-minute meeting agenda from goal and questions.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Generate a 30-minute meeting agenda from goal and questions.")
    p.add_argument("--goal",required=True);p.add_argument("--questions",default="");a=p.parse_args()
    print(f"# Meeting prep\nGoal: {a.goal}\n0-5 context\n5-20 questions:")
    for q in [x.strip() for x in a.questions.split(";") if x.strip()]: print("-",q)
    print("20-28 next step or kind close\n28-30 thanks and promises")

if __name__=="__main__":
    main()
