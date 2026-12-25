#!/usr/bin/env python3
"""Flag personal items sitting in a team workspace CSV.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,csv
def main():
    p=argparse.ArgumentParser(description="Audit CSV columns item,workspace,kind; flag kind=personal in a team workspace.")
    p.add_argument("csv_file"); args=p.parse_args(); flags=0; rows=0
    with open(args.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows+=1
            if (row.get("kind") or "").strip().lower()=="personal" and "team" in (row.get("workspace") or "").lower():
                print(f"PERSONAL IN TEAM WORKSPACE: {row.get('item','?')}"); flags+=1
    print(f"rows={rows} flags={flags}")
if __name__=="__main__": main()
