#!/usr/bin/env python3
"""Find overlaps in a simple ICS file.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def parse_ics(text):
    events, cur = [], {}
    for line in text.splitlines():
        line = line.strip()
        if line == "BEGIN:VEVENT": cur = {}
        elif line == "END:VEVENT" and cur: events.append(cur)
        elif ":" in line:
            k, v = line.split(":", 1); cur[k.split(";")[0]] = v
    out = []
    for e in events:
        try:
            start = datetime.strptime(e["DTSTART"][:15], "%Y%m%dT%H%M%S")
            end = datetime.strptime(e["DTEND"][:15], "%Y%m%dT%H%M%S")
            out.append((start, end, e.get("SUMMARY","(untitled)")))
        except (KeyError, ValueError): continue
    return sorted(out)
def main():
    p = argparse.ArgumentParser(description="List overlapping events in an .ics file (basic DTSTART/DTEND parsing).")
    p.add_argument("ics_file", nargs="?"); p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    demo = "BEGIN:VEVENT\nDTSTART:20261226T090000\nDTEND:20261226T100000\nSUMMARY:Client call\nEND:VEVENT\nBEGIN:VEVENT\nDTSTART:20261226T093000\nDTEND:20261226T103000\nSUMMARY:Team standup\nEND:VEVENT\n"
    text = demo if a.demo else open(a.ics_file, encoding="utf-8").read() if a.ics_file else p.error("give an ICS file or --demo")
    events = parse_ics(text); found = 0
    for i, (s1, e1, t1) in enumerate(events):
        for s2, e2, t2 in events[i+1:]:
            if s2 < e1 and s1 < e2:
                print(f"OVERLAP {t1} ({s1:%H:%M}-{e1:%H:%M}) x {t2} ({s2:%H:%M}-{e2:%H:%M})"); found += 1
    print(f"{found} overlap(s) among {len(events)} events")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
