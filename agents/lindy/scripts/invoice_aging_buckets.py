#!/usr/bin/env python3
"""Bucket a CSV of invoices (number,amount,due) by days overdue for chase cadence."""
import argparse,csv,datetime,collections
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file")
    p.add_argument("--today",default=datetime.date.today().isoformat())
    a=p.parse_args(); today=datetime.date.fromisoformat(a.today)
    buckets=collections.Counter(); totals=collections.Counter()
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            days=(today-datetime.date.fromisoformat(row["due"].strip())).days
            b="current" if days<=0 else "1-7" if days<=7 else "8-30" if days<=30 else "31+"
            buckets[b]+=1; totals[b]+=float(row.get("amount") or 0)
            print(row.get("number","?"),f"{days}d overdue",b)
    for b in ("current","1-7","8-30","31+"):
        print(b,buckets[b],"invoice(s), total",f"{totals[b]:.2f}")
    return 0
if __name__=="__main__": raise SystemExit(main())
