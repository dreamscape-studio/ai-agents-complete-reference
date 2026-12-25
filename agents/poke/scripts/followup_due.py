#!/usr/bin/env python3
"""List follow-ups due from a CSV (person,matter,last_contact,chases)."""
import argparse, csv
from datetime import date

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="CSV with person,matter,last_contact,chases")
    p.add_argument("--after-days", type=int, default=3)
    p.add_argument("--max-chases", type=int, default=3)
    p.add_argument("--today", help="YYYY-MM-DD (default today)")
    a = p.parse_args()
    today = date.fromisoformat(a.today) if a.today else date.today()
    with open(a.file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            waited = (today - date.fromisoformat(row["last_contact"])).days
            chases = int(row.get("chases") or 0)
            if waited >= a.after_days and chases < a.max_chases:
                print(f"DUE chase {chases + 1}: {row['person']} - {row['matter']} ({waited}d)")
            elif chases >= a.max_chases:
                print(f"STOP (cap reached): {row['person']} - {row['matter']}")

if __name__ == "__main__": main()
