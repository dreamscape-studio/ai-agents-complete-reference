#!/usr/bin/env python3
"""Beta Feedback Summarizer — Fambot family-logistics utility.

Count beta feedback entries by category and repeat status from a CSV
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 beta_feedback_summarizer.py --help
"""
import argparse, csv
from collections import Counter
def main():
    p=argparse.ArgumentParser(description="Summarise beta feedback log. CSV columns: date,category,repeated (yes/no),impact.")
    p.add_argument("file"); a=p.parse_args()
    rows=list(csv.DictReader(open(a.file,encoding="utf-8")))
    cats=Counter(r.get("category","uncategorised").strip() or "uncategorised" for r in rows)
    repeats=[r for r in rows if r.get("repeated","").strip().lower() in ("yes","y","true")]
    print(f"total reports: {len(rows)}")
    for cat,count in cats.most_common(): print(f"  {cat}: {count}")
    print(f"repeated patterns: {len(repeats)}")
    for r in repeats: print(f"  repeat {r.get('date','?')} {r.get('category','?')}: {r.get('impact','')}")
if __name__=="__main__": main()
