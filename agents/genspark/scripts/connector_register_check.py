#!/usr/bin/env python3
"""Validate a connector register CSV for missing revocation paths."""
import argparse,sys

import csv
REQ=["account","purpose","scope","revoke","last_checked"]
def main():
    p=argparse.ArgumentParser(description="Check a connector register CSV has purpose, scope and revocation for every row.")
    p.add_argument("file"); a=p.parse_args(); rows=list(csv.DictReader(open(a.file,newline="",encoding="utf-8")))
    problems=0
    for i,row in enumerate(rows,2):
        for field in REQ:
            if not (row.get(field) or "").strip(): print(f"row {i}: missing {field}"); problems+=1
        if "write" in (row.get("scope") or "").lower(): print(f"row {i}: write scope, confirm approval gate")
    print(f"rows={len(rows)} problems={problems}"); sys.exit(1 if problems else 0)
if __name__=="__main__": main()
