#!/usr/bin/env python3
"""Track plan plus spend against a monthly ceiling.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="Sum cost CSV (item,amount) against a monthly ceiling.")
    p.add_argument("csv_file", nargs="?"); p.add_argument("--demo", action="store_true")
    p.add_argument("--ceiling", type=float, default=60.0)
    a = p.parse_args()
    rows = ([{"item":"Martin Pro monthly (published 2026-12-25)","amount":"49"},{"item":"Purchases via assistant","amount":"8"}]
            if a.demo else list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8"))) if a.csv_file else p.error("give a CSV file or --demo"))
    total = 0.0
    for r in rows:
        total += float(r["amount"]); print(f"{float(r['amount']):8.2f}  {r['item']}")
    print(f"total {total:.2f} of ceiling {a.ceiling:.2f}: {'OVER by %.2f' % (total-a.ceiling) if total > a.ceiling else 'within ceiling'}")
    return 1 if total > a.ceiling else 0


if __name__ == "__main__":
    raise SystemExit(main())
