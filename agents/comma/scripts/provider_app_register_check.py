#!/usr/bin/env python3
"""Check a provider-app register for forgotten apps registered in your name.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,csv
def main():
    p=argparse.ArgumentParser(description="Audit CSV columns app,provider,scopes,owner,revoke; flag missing owner or revocation path.")
    p.add_argument("csv_file"); args=p.parse_args(); problems=0; rows=0
    with open(args.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows+=1
            for field in ("owner","revoke","scopes"):
                if not (row.get(field) or "").strip(): print(f"MISSING {field}: {row.get('app','?')}"); problems+=1
    print(f"rows={rows} problems={problems}")
if __name__=="__main__": main()
