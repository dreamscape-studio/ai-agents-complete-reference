#!/usr/bin/env python3
"""Check claim CSV: claim,source,official,verified,flag.
Unverified claims must carry flag NOT VERIFIED."""
import argparse, csv, sys
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file")
    a=p.parse_args(); bad=0
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for n,row in enumerate(csv.DictReader(f),2):
            verified=(row.get("verified") or "").strip().lower() in {"yes","true","1"}
            flag=(row.get("flag") or "").strip().upper()
            if not (row.get("source") or "").strip():
                print(f"line {n}: claim without source"); bad+=1
            if not verified and flag!="NOT VERIFIED":
                print(f"line {n}: unverified claim not flagged NOT VERIFIED"); bad+=1
    print(f"problems: {bad}"); return 1 if bad else 0
if __name__=="__main__": sys.exit(main())
