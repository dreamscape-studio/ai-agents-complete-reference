#!/usr/bin/env python3
"""Score inbox CSV rows (sender,subject,days_waiting,vip) for decision order."""
import argparse, csv

KEYWORDS = {"deadline": 30, "invoice": 25, "contract": 25, "urgent": 20,
            "confirm": 15, "meeting": 10, "newsletter": -20, "sale": -15}

def score(row):
    s = int(row.get("days_waiting") or 0) * 2
    if (row.get("vip") or "").strip().lower() in ("1", "yes", "true"): s += 40
    subject = (row.get("subject") or "").lower()
    s += sum(v for k, v in KEYWORDS.items() if k in subject)
    return s

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="CSV with sender,subject,days_waiting,vip")
    a = p.parse_args()
    with open(a.file, newline="", encoding="utf-8") as f:
        rows = sorted(csv.DictReader(f), key=score, reverse=True)
    for r in rows: print(f"{score(r):4d}  {r.get('sender','')}  {r.get('subject','')}")

if __name__ == "__main__": main()
