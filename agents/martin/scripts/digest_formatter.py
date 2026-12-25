#!/usr/bin/env python3
"""Format digest items into capped sections.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


SECTIONS = ["needs-reply", "deadline-48h", "money", "fyi"]
def main():
    p = argparse.ArgumentParser(description="Format JSON digest items [{section,sender,subject,deadline}] with an FYI cap.")
    p.add_argument("json_file", nargs="?"); p.add_argument("--demo", action="store_true")
    p.add_argument("--fyi-cap", type=int, default=5)
    a = p.parse_args()
    items = ([{"section":"needs-reply","sender":"Alex","subject":"Quote","deadline":"today"},
              {"section":"fyi","sender":"News","subject":"Digest","deadline":""}]
             if a.demo else json.load(open(a.json_file, encoding="utf-8")) if a.json_file else p.error("give a JSON file or --demo"))
    grouped = defaultdict(list)
    for it in items: grouped[it.get("section","fyi")].append(it)
    for s in SECTIONS:
        rows = grouped.get(s, [])
        print(f"## {s} ({len(rows)})")
        shown = rows[:a.fyi_cap] if s == "fyi" else rows
        for r in shown: print(f"- {r.get('sender','?')}: {r.get('subject','')} {r.get('deadline','')}".rstrip())
        if s == "fyi" and len(rows) > a.fyi_cap: print(f"- (+{len(rows)-a.fyi_cap} more FYI suppressed by cap)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
