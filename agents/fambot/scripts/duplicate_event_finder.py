#!/usr/bin/env python3
"""Duplicate Event Finder — Fambot family-logistics utility.

Find likely duplicate calendar entries in a CSV by normalised title and date
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 duplicate_event_finder.py --help
"""
import argparse, csv, re
from collections import defaultdict
def norm(s): return re.sub(r"[^a-z0-9]+"," ",s.lower()).strip()
def main():
    p=argparse.ArgumentParser(description="Find likely duplicate events. CSV columns: title,date,time,source.")
    p.add_argument("file"); a=p.parse_args()
    rows=list(csv.DictReader(open(a.file,encoding="utf-8")))
    groups=defaultdict(list)
    for r in rows: groups[(norm(r.get("title","")),r.get("date","").strip())].append(r)
    found=0
    for (title,date),group in sorted(groups.items()):
        if len(group)>1:
            found+=1; print(f"possible duplicate: {title} on {date}")
            for r in group: print(f"  time={r.get('time','?')} source={r.get('source','?')} title={r.get('title','?')}")
    print(f"# {found} duplicate group(s) among {len(rows)} events")
if __name__=="__main__": main()
