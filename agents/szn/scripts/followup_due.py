#!/usr/bin/env python3
"""List overdue follow-ups from CSV: task,due,status.
Status done/closed/refused/opted-out are excluded."""
import argparse, csv, sys
from datetime import date
DONE={"done","closed","refused","opted-out","opted out"}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file"); p.add_argument("--today",default=date.today().isoformat())
    a=p.parse_args(); today=date.fromisoformat(a.today); n=0
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["status"].strip().lower() in DONE: continue
            due=date.fromisoformat(row["due"].strip())
            if due<today:
                print(f"OVERDUE {(today-due).days}d {row['task']}"); n+=1
    print(f"overdue: {n}"); return 0
if __name__=="__main__": sys.exit(main())
