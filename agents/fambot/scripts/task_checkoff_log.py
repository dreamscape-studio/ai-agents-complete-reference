#!/usr/bin/env python3
"""Task Check-Off Log — Fambot family-logistics utility.

Summarise done and open family tasks per parent from a CSV
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 task_checkoff_log.py --help
"""
import argparse, csv
from collections import Counter, defaultdict
def main():
    p=argparse.ArgumentParser(description="Summarise checked-off tasks. CSV columns: task,owner,status (done/open).")
    p.add_argument("file"); a=p.parse_args()
    rows=list(csv.DictReader(open(a.file,encoding="utf-8")))
    per=defaultdict(Counter)
    for r in rows:
        status=r.get("status","open").strip().lower()
        per[r.get("owner","").strip() or "unassigned"][status]+=1
    for owner in sorted(per):
        c=per[owner]; total=sum(c.values())
        print(f"{owner:20} done {c.get('done',0)}/{total}  open {c.get('open',0)}")
    for r in rows:
        if r.get("status","").strip().lower()!="done":
            print(f"open: {r.get('task','?')} (owner: {r.get('owner','').strip() or 'UNASSIGNED'})")
if __name__=="__main__": main()
