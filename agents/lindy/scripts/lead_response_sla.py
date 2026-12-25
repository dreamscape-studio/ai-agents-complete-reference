#!/usr/bin/env python3
"""Compute lead first-response times from CSV: lead,arrived,replied (ISO timestamps)."""
import argparse,csv,datetime
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file")
    p.add_argument("--target-minutes",type=float,default=60)
    a=p.parse_args(); times=[]; breaches=0
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            delta=(datetime.datetime.fromisoformat(row["replied"])-datetime.datetime.fromisoformat(row["arrived"])).total_seconds()/60
            times.append(delta); breaches+=delta>a.target_minutes
            print(row.get("lead","?"),f"{delta:.0f} min","BREACH" if delta>a.target_minutes else "ok")
    if times: print(f"average {sum(times)/len(times):.0f} min; {breaches}/{len(times)} over target")
    return 0
if __name__=="__main__": raise SystemExit(main())
