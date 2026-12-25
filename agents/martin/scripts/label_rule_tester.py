#!/usr/bin/env python3
"""Test Gmail label rules on sample messages before applying.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="Apply label rules JSON {label:[keywords]} to messages CSV (sender,subject) and show counts plus samples.")
    p.add_argument("csv_file", nargs="?"); p.add_argument("--rules", help="JSON file of label to keywords")
    p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    rules = {"Receipts":["receipt","invoice paid"], "Action":["sign-off","approval needed"]}
    rows = ([{"sender":"shop@example.com","subject":"Your receipt"},{"sender":"alex@example.com","subject":"Approval needed: quote"},
             {"sender":"news@example.com","subject":"Weekly digest"}]
            if a.demo else list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8"))) if a.csv_file else p.error("give a CSV file or --demo"))
    if a.rules: rules = json.load(open(a.rules, encoding="utf-8"))
    counts = Counter(); samples = defaultdict(list)
    for r in rows:
        text = (r.get("sender","") + " " + r.get("subject","")).lower(); matched = False
        for label, words in rules.items():
            if any(w.lower() in text for w in words):
                counts[label] += 1; samples[label].append(r.get("subject","")); matched = True
        if not matched: counts["(unlabelled)"] += 1
    for label, n in counts.most_common():
        print(f"{label}: {n}  samples: {samples[label][:3]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
