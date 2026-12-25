#!/usr/bin/env python3
"""RSVP Tally — Fambot family-logistics utility.

Count RSVP answers from a CSV and list replies still open past their reply-by date
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 rsvp_tally.py --help
"""
import argparse, csv, datetime
from collections import Counter
def main():
    p=argparse.ArgumentParser(description="Tally RSVPs from CSV. Columns: event,child,reply_by,answer (yes/no/blank).")
    p.add_argument("file"); p.add_argument("--today",default=datetime.date.today().isoformat())
    a=p.parse_args(); today=datetime.date.fromisoformat(a.today)
    rows=list(csv.DictReader(open(a.file,encoding="utf-8")))
    counts=Counter((r.get("answer","").strip().lower() or "open") for r in rows)
    print("answers:",dict(counts))
    for r in rows:
        if not r.get("answer","").strip():
            try: late=datetime.date.fromisoformat(r["reply_by"].strip())<today
            except Exception: late=False
            print(("OVERDUE " if late else "open    ")+f"{r.get('reply_by','?')} {r.get('child','?')} {r.get('event','?')}")
if __name__=="__main__": main()
