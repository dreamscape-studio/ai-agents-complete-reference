#!/usr/bin/env python3
"""Lint a CSV approval queue: action,approver,expires,cost. Flags missing/stale rows."""
import argparse,csv,datetime,sys
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file")
    p.add_argument("--today",default=datetime.date.today().isoformat())
    a=p.parse_args(); today=datetime.date.fromisoformat(a.today); bad=0
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for i,row in enumerate(csv.DictReader(f),2):
            issues=[k for k in ("action","approver","expires") if not (row.get(k) or "").strip()]
            try:
                if row.get("expires") and datetime.date.fromisoformat(row["expires"].strip())<today: issues.append("expired")
            except ValueError: issues.append("bad expires date")
            if issues: bad+=1; print(f"line {i}: {', '.join(issues)} :: {row}")
    print(f"{bad} problem row(s)"); return 1 if bad else 0
if __name__=="__main__": raise SystemExit(main())
