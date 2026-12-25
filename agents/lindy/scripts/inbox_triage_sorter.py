#!/usr/bin/env python3
"""Score a CSV inbox export (sender,subject) for triage order. Offline heuristic."""
import argparse,csv
URGENT=("urgent","deadline","overdue","invoice","payment","complaint","legal","today")
def score(row,vips):
    s=0; text=(row.get("subject") or "").lower()
    s+=sum(3 for w in URGENT if w in text)
    if (row.get("sender") or "").lower() in vips: s+=5
    return s
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file")
    p.add_argument("--vip",action="append",default=[],help="VIP sender, repeatable")
    a=p.parse_args(); vips={v.lower() for v in a.vip}
    with open(a.csv_file,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    for r in sorted(rows,key=lambda r:-score(r,vips)):
        print(f"{score(r,vips):3d}  {r.get('sender','')}  {r.get('subject','')}")
    return 0
if __name__=="__main__": raise SystemExit(main())
