#!/usr/bin/env python3
"""Calendar Conflict Checker — Fambot family-logistics utility.

Find overlapping events in a CSV of start and end times
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 calendar_conflict_checker.py --help
"""
import argparse, csv, datetime
def parse(s):
    return datetime.datetime.fromisoformat(s.strip())
def main():
    p=argparse.ArgumentParser(description="Find overlapping events. CSV columns: title,start,end (ISO datetimes).")
    p.add_argument("file"); a=p.parse_args()
    rows=[]
    for r in csv.DictReader(open(a.file,encoding="utf-8")):
        try: rows.append((parse(r["start"]),parse(r["end"]),r.get("title","?")))
        except Exception: print("skip bad row:",r)
    rows.sort(); conflicts=0
    for i in range(len(rows)):
        for j in range(i+1,len(rows)):
            if rows[j][0]>=rows[i][1]: break
            conflicts+=1
            print(f"conflict: {rows[i][2]} ({rows[i][0]}-{rows[i][1].time()}) overlaps {rows[j][2]} ({rows[j][0]}-{rows[j][1].time()})")
    print(f"# {conflicts} conflict(s) among {len(rows)} events")
if __name__=="__main__": main()
