#!/usr/bin/env python3
"""Summarise a bring-your-own-key spend ledger CSV.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,csv,collections
def main():
    p=argparse.ArgumentParser(description="Sum own-key spend by model from CSV columns date,model,cost.")
    p.add_argument("csv_file"); args=p.parse_args(); totals=collections.Counter(); n=0
    with open(args.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try: totals[row.get("model","unknown")]+=float(row.get("cost") or 0); n+=1
            except ValueError: print(f"skipped bad cost row: {row}")
    for m,c in totals.most_common(): print(f"{m}: {c:.2f}")
    print(f"rows={n} total={sum(totals.values()):.2f}")
if __name__=="__main__": main()
