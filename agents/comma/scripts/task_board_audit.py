#!/usr/bin/env python3
"""Audit a CSV export of a Comma-style task board.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,csv,collections,datetime
def main():
    p=argparse.ArgumentParser(description="Count task states and flag ageing needs-review items in a CSV with columns title,state,updated (YYYY-MM-DD).")
    p.add_argument("csv_file"); p.add_argument("--stale-days",type=int,default=7)
    args=p.parse_args(); today=datetime.date.today(); counts=collections.Counter(); stale=[]
    with open(args.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            state=(row.get("state") or "unknown").strip().lower(); counts[state]+=1
            try: upd=datetime.date.fromisoformat((row.get("updated") or "").strip())
            except ValueError: continue
            if state=="needs-review" and (today-upd).days>args.stale_days: stale.append((row.get("title","?"),(today-upd).days))
    for k,v in sorted(counts.items()): print(f"{k}: {v}")
    for t,d in stale: print(f"STALE needs-review ({d}d): {t}")
    print(f"total={sum(counts.values())} stale_needs_review={len(stale)}")
if __name__=="__main__": main()
