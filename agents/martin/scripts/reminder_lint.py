#!/usr/bin/env python3
"""Lint reminders for stale, duplicate or unactionable entries.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="Lint reminder CSV (text,when,done) for stale, duplicate and vague entries.")
    p.add_argument("csv_file", nargs="?"); p.add_argument("--demo", action="store_true")
    p.add_argument("--today", help="YYYY-MM-DD")
    a = p.parse_args(); today = date.fromisoformat(a.today) if a.today else date.today()
    rows = ([{"text":"Call Alex about quote","when":"2026-12-20","done":"no"},
             {"text":"Stuff","when":"2026-12-27","done":"no"},
             {"text":"Call Alex about quote","when":"2026-12-27","done":"no"}]
            if a.demo else list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8"))) if a.csv_file else p.error("give a CSV file or --demo"))
    seen = Counter(r["text"].strip().lower() for r in rows); issues = 0
    for r in rows:
        if str(r.get("done","")).lower() in ("yes","true","1"): continue
        if date.fromisoformat(r["when"]) < today: print(f"STALE {r['text']} ({r['when']})"); issues += 1
        if seen[r["text"].strip().lower()] > 1: print(f"DUPLICATE {r['text']}"); issues += 1
        if len(r["text"].split()) < 3: print(f"VAGUE {r['text']!r}: name the action and object"); issues += 1
    print(f"{issues} issue(s) in {len(rows)} reminders")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
