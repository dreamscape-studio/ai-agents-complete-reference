#!/usr/bin/env python3
"""Which contacts are due a touch, from CSV.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="List contacts due a touch from CSV (name,last_contact,cadence_days,never_contact).")
    p.add_argument("csv_file", nargs="?"); p.add_argument("--demo", action="store_true")
    p.add_argument("--today", help="YYYY-MM-DD")
    a = p.parse_args(); today = date.fromisoformat(a.today) if a.today else date.today()
    rows = ([{"name":"Alex","last_contact":"2026-11-01","cadence_days":"30","never_contact":"no"},
             {"name":"Private","last_contact":"2026-01-01","cadence_days":"7","never_contact":"yes"}]
            if a.demo else list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8"))) if a.csv_file else p.error("give a CSV file or --demo"))
    for r in rows:
        if str(r.get("never_contact","")).lower() in ("yes","true","1"):
            print(f"SKIP {r['name']}: never-contact list"); continue
        due = date.fromisoformat(r["last_contact"]) + timedelta(days=int(r["cadence_days"]))
        print(f"{'DUE ' if due <= today else 'ok  '} {r['name']}: next touch {due.isoformat()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
