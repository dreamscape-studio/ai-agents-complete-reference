#!/usr/bin/env python3
"""Sort a CSV of emails (sender,subject,deadline) by urgency keywords, to rehearse inbox rules."""
import argparse, csv, sys
URGENT = ["urgent","deadline","invoice","contract","overdue","action required","expires","payment due"]
def score(row):
    text = (row.get("subject","") + " " + row.get("sender","")).lower()
    return sum(2 for k in URGENT if k in text) + (1 if row.get("deadline") else 0)
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file", help="CSV with sender,subject,deadline columns")
    a = p.parse_args()
    with open(a.csv_file, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in sorted(rows, key=score, reverse=True):
        print(f"{score(row):>2}  {row.get('sender','?')}  {row.get('subject','')}  {row.get('deadline','')}")
    print("Use the ordering to define 'urgent' in your text to Doti.", file=sys.stderr)
if __name__ == "__main__":
    main()
