#!/usr/bin/env python3
"""Sign-Up Deadline Sorter — Fambot family-logistics utility.

Sort sign-ups by closing date and show the gap before each event
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 signup_deadline_sorter.py --help
"""
import argparse, csv, datetime
def main():
    p=argparse.ArgumentParser(description="Sort sign-ups by closing date. CSV columns: opportunity,closes,event,decided (yes/no).")
    p.add_argument("file"); p.add_argument("--today",default=datetime.date.today().isoformat())
    a=p.parse_args(); today=datetime.date.fromisoformat(a.today)
    rows=list(csv.DictReader(open(a.file,encoding="utf-8")))
    def closes(r):
        try: return datetime.date.fromisoformat(r["closes"].strip())
        except Exception: return datetime.date.max
    for r in sorted(rows,key=closes):
        c=closes(r)
        try: gap=(datetime.date.fromisoformat(r["event"].strip())-c).days
        except Exception: gap="?"
        decided=r.get("decided","").strip().lower() in ("yes","y","true")
        flag="decided" if decided else ("CLOSED undecided" if c<today else f"decide within {(c-today).days} day(s)")
        print(f"closes {r.get('closes','?')}  event {r.get('event','?')}  gap {gap} day(s)  {r.get('opportunity','?'):35} {flag}")
if __name__=="__main__": main()
