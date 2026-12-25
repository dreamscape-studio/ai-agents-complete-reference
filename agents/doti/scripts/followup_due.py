#!/usr/bin/env python3
"""List follow-ups due from a CSV of task,delegated_date,followup_days."""
import argparse, csv
from datetime import date, timedelta
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file")
    p.add_argument("--today", help="YYYY-MM-DD, defaults to today")
    a = p.parse_args()
    today = date.fromisoformat(a.today) if a.today else date.today()
    with open(a.csv_file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            due = date.fromisoformat(row["delegated_date"]) + timedelta(days=int(row["followup_days"]))
            status = "DUE" if due <= today else f"in {(due-today).days}d"
            print(f"{status:>6}  {due}  {row['task']}")
    print("Background work still needs a check-in date; silence is not success.")
if __name__ == "__main__":
    main()
