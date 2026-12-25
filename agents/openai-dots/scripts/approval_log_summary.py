#!/usr/bin/env python3
"""Summarise an approval log CSV by action and decision.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It counts approved, rejected, and pending rows per action type.
"""
import argparse

import csv, collections
def run(args):
    counts = collections.Counter()
    with open(args.file, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            counts[(row.get("action","?"), row.get("decision","?"))] += 1
    for (action, decision), n in sorted(counts.items()):
        print(f"{action}: {decision} = {n}")
    return 0

def main():
    p = argparse.ArgumentParser(description="Summarise an approval log CSV by action and decision. It counts approved, rejected, and pending rows per action type.")
    p.add_argument("--file", required=True, help="CSV with action,decision columns")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
