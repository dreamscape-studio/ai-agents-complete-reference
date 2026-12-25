#!/usr/bin/env python3
"""Deadline Countdown — Fambot family-logistics utility.

Sort named deadlines by days remaining from a reference date
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 deadline_countdown.py --help
"""
import argparse, datetime, sys
def main():
    p=argparse.ArgumentParser(description="Sort deadlines by days remaining. Input lines: YYYY-MM-DD label.")
    p.add_argument("file",help="text file or - for stdin"); p.add_argument("--today",default=datetime.date.today().isoformat())
    a=p.parse_args(); today=datetime.date.fromisoformat(a.today)
    text=sys.stdin.read() if a.file=="-" else open(a.file,encoding="utf-8").read()
    items=[]
    for line in text.splitlines():
        parts=line.strip().split(None,1)
        if len(parts)<2: continue
        try: d=datetime.date.fromisoformat(parts[0])
        except ValueError: print("skip (bad date):",line); continue
        items.append(((d-today).days,d,parts[1]))
    for days,d,label in sorted(items):
        when="today" if days==0 else (f"{-days} day(s) ago" if days<0 else f"in {days} day(s)")
        print(f"{d}  {when:15} {label}")
if __name__=="__main__": main()
