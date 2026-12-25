#!/usr/bin/env python3
"""Validate a channel register CSV.

Expected columns: channel,identity,allowlist,group_behaviour,disconnect,last_tested.
Flags missing fields, duplicate channel+identity pairs and stale test dates.
Read-only.
"""
import argparse, csv, datetime, sys

REQUIRED = ["channel", "identity", "allowlist", "group_behaviour", "disconnect", "last_tested"]

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csvfile", help="channel register CSV")
    ap.add_argument("--stale-days", type=int, default=90, help="flag last_tested older than this")
    args = ap.parse_args()
    problems = 0
    seen = set()
    today = datetime.date.today()
    with open(args.csvfile, newline="", encoding="utf-8") as f:
        for n, row in enumerate(csv.DictReader(f), 2):
            for field in REQUIRED:
                if not (row.get(field) or "").strip():
                    print(f"line {n}: missing {field}"); problems += 1
            key = ((row.get("channel") or "").strip().lower(), (row.get("identity") or "").strip().lower())
            if key in seen:
                print(f"line {n}: duplicate channel+identity {key}"); problems += 1
            seen.add(key)
            raw = (row.get("last_tested") or "").strip()
            try:
                tested = datetime.date.fromisoformat(raw)
                if (today - tested).days > args.stale_days:
                    print(f"line {n}: last_tested {raw} is stale"); problems += 1
            except ValueError:
                if raw:
                    print(f"line {n}: last_tested {raw!r} is not YYYY-MM-DD"); problems += 1
    print(f"{len(seen)} channel row(s), {problems} problem(s).")
    return 0 if problems == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
