#!/usr/bin/env python3
"""Age open commitments from a CSV by due date.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It lists commitments due within N days of a reference date you supply.
"""
import argparse

import csv, datetime
def run(args):
    ref = datetime.date.fromisoformat(args.today)
    with open(args.file, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            due = datetime.date.fromisoformat(row["due"])
            if 0 <= (due - ref).days <= args.days:
                print(f"{due} {row.get('owner','?')}: {row.get('promise','?')}")
    return 0

def main():
    p = argparse.ArgumentParser(description="Age open commitments from a CSV by due date. It lists commitments due within N days of a reference date you supply.")
    p.add_argument("--file", required=True, help="CSV with promise,owner,due columns")
    p.add_argument("--today", required=True, help="reference date YYYY-MM-DD")
    p.add_argument("--days", type=int, required=True, help="window in days")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
