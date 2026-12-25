#!/usr/bin/env python3
"""Assign model tiers to tasks by judgement level.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,csv
def tier(score):
    return "strong/hosted-or-own-key" if score>=8 else "mid" if score>=4 else "cheap/free-model"
def main():
    p=argparse.ArgumentParser(description="Route CSV tasks (title,judgement 0-10) to a model tier; formatting should not pay premium rates.")
    p.add_argument("csv_file"); args=p.parse_args()
    with open(args.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try: s=float(row.get("judgement") or 0)
            except ValueError: s=0
            print(f"{row.get('title','?')}: judgement={s:g} -> {tier(s)}")
if __name__=="__main__": main()
