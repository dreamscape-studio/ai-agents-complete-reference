#!/usr/bin/env python3
"""Audit a connected-accounts register CSV.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,csv,datetime
def main():
    p=argparse.ArgumentParser(description="Flag register rows (account,scope,revoke,last_checked) missing revocation paths or stale checks.")
    p.add_argument("csv_file"); p.add_argument("--stale-days",type=int,default=90); args=p.parse_args()
    today=datetime.date.today(); problems=0; rows=0
    with open(args.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows+=1; acct=row.get("account","?")
            if not (row.get("revoke") or "").strip(): print(f"MISSING revoke path: {acct}"); problems+=1
            if "write" in (row.get("scope") or "").lower(): print(f"WRITE scope, confirm still needed: {acct}")
            try:
                d=datetime.date.fromisoformat((row.get("last_checked") or "").strip())
                if (today-d).days>args.stale_days: print(f"STALE check ({(today-d).days}d): {acct}"); problems+=1
            except ValueError: print(f"NO last_checked date: {acct}"); problems+=1
    print(f"rows={rows} problems={problems}")
if __name__=="__main__": main()
