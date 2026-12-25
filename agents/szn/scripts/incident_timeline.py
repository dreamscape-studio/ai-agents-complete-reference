#!/usr/bin/env python3
"""Sort incident CSV (timestamp,event) and print gaps in minutes.
Timestamps ISO format, e.g. 2026-12-25T14:30."""
import argparse, csv, sys
from datetime import datetime
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file")
    a=p.parse_args(); events=[]
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            events.append((datetime.fromisoformat(row["timestamp"].strip()),row["event"].strip()))
    events.sort(); prev=None
    for when,event in events:
        gap="" if prev is None else f" (+{(when-prev).total_seconds()/60:.0f} min)"
        print(when.isoformat(),event+gap); prev=when
    return 0
if __name__=="__main__": sys.exit(main())
