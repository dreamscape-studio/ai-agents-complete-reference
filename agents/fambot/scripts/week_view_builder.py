#!/usr/bin/env python3
"""Week View Builder — Fambot family-logistics utility.

Group a CSV of family events into a day-by-day week view
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 week_view_builder.py --help
"""
import argparse, csv, datetime
from collections import defaultdict
def main():
    p=argparse.ArgumentParser(description="Build a week view from CSV. Columns: date,time,child,event.")
    p.add_argument("file"); p.add_argument("--start",help="week start YYYY-MM-DD; default earliest event")
    a=p.parse_args(); rows=list(csv.DictReader(open(a.file,encoding="utf-8")))
    days=defaultdict(list); dates=[]
    for r in rows:
        try: d=datetime.date.fromisoformat(r["date"].strip())
        except Exception: continue
        dates.append(d); days[d].append(r)
    if not dates: print("no dated events"); return
    start=datetime.date.fromisoformat(a.start) if a.start else min(dates)
    for offset in range(7):
        d=start+datetime.timedelta(days=offset)
        print(f"## {d} {d.strftime('%A')}")
        for r in sorted(days.get(d,[]),key=lambda x:x.get("time","")):
            print(f"  {r.get('time','--:--')}  {r.get('child','?'):15} {r.get('event','?')}")
        if not days.get(d): print("  (nothing scheduled)")
if __name__=="__main__": main()
