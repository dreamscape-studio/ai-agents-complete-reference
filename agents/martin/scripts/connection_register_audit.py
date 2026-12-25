#!/usr/bin/env python3
"""Audit a connected-accounts register for stale entries.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="Audit register CSV (service,account,scope,revoke,last_checked) for missing revocation paths and stale checks.")
    p.add_argument("csv_file", nargs="?"); p.add_argument("--demo", action="store_true")
    p.add_argument("--today", help="YYYY-MM-DD"); p.add_argument("--stale-days", type=int, default=30)
    a = p.parse_args(); today = date.fromisoformat(a.today) if a.today else date.today()
    rows = ([{"service":"Gmail","account":"work","scope":"read+draft","revoke":"Google account permissions","last_checked":"2026-12-20"},
             {"service":"Slack","account":"old workspace","scope":"read","revoke":"","last_checked":"2026-09-01"}]
            if a.demo else list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8"))) if a.csv_file else p.error("give a CSV file or --demo"))
    issues = 0
    for r in rows:
        if not str(r.get("revoke","")).strip(): print(f"NO REVOKE PATH {r['service']} {r['account']}"); issues += 1
        age = (today - date.fromisoformat(r["last_checked"])).days
        if age > a.stale_days: print(f"STALE {r['service']} {r['account']}: checked {age} days ago"); issues += 1
    print(f"{issues} issue(s) across {len(rows)} connections")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
