#!/usr/bin/env python3
"""List retention-due tasks from CSV: task,date,keep_days.
Retention until deletion is documented for szn; this tracks your own schedule."""
import argparse, csv, sys
from datetime import date, timedelta
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file"); p.add_argument("--today",default=date.today().isoformat(),
        help="reference date YYYY-MM-DD (default today)")
    a=p.parse_args(); today=date.fromisoformat(a.today); due=0
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            start=date.fromisoformat(row["date"].strip())
            when=start+timedelta(days=int(row["keep_days"]))
            if when<=today:
                print(f"DUE {when} {row['task']}"); due+=1
    print(f"due: {due}"); return 0
if __name__=="__main__": sys.exit(main())
