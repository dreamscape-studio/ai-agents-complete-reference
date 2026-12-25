#!/usr/bin/env python3
"""Audit a CSV connection register: service,connected,scope,revoke,last_checked."""
import argparse,csv,datetime
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file")
    p.add_argument("--stale-days",type=int,default=90)
    p.add_argument("--today",default=datetime.date.today().isoformat())
    a=p.parse_args(); today=datetime.date.fromisoformat(a.today); issues=0
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            probs=[]
            if not (row.get("revoke") or "").strip(): probs.append("no revocation path")
            if not (row.get("scope") or "").strip(): probs.append("no scope recorded")
            lc=(row.get("last_checked") or "").strip()
            if not lc: probs.append("never checked")
            elif (today-datetime.date.fromisoformat(lc)).days>a.stale_days: probs.append("stale check")
            if probs: issues+=1; print(row.get("service","?"),"::",", ".join(probs))
    print(f"{issues} integration(s) need attention"); return 1 if issues else 0
if __name__=="__main__": raise SystemExit(main())
