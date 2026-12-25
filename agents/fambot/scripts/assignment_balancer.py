#!/usr/bin/env python3
"""Assignment Balancer — Fambot family-logistics utility.

Count tasks per parent in a CSV and suggest owners for unassigned tasks
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 assignment_balancer.py --help
"""
import argparse, csv
from collections import Counter
def main():
    p=argparse.ArgumentParser(description="Balance family tasks. CSV columns: task,owner (blank = unassigned).")
    p.add_argument("file"); p.add_argument("--parents",default="Parent A,Parent B",help="comma-separated parent names")
    a=p.parse_args(); parents=[x.strip() for x in a.parents.split(",") if x.strip()]
    rows=list(csv.DictReader(open(a.file,encoding="utf-8")))
    counts=Counter(r["owner"].strip() for r in rows if r.get("owner","").strip())
    for parent in parents: counts.setdefault(parent,0)
    print("current load:",dict(counts))
    for r in rows:
        if not r.get("owner","").strip():
            owner=min(parents,key=lambda x:counts[x]); counts[owner]+=1
            print(f"suggest: {r.get('task','?')} -> {owner}")
    print("balanced load:",dict(counts))
if __name__=="__main__": main()
