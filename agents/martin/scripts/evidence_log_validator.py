#!/usr/bin/env python3
"""Validate a delegation log for evidence of done.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="Check delegation log CSV (task,approved,cost,evidence,verdict) for gaps.")
    p.add_argument("csv_file", nargs="?"); p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    rows = ([{"task":"Cc-to-schedule workshop","approved":"yes","cost":"0","evidence":"event link","verdict":"good"},
             {"task":"Wake-up briefing","approved":"yes","cost":"0","evidence":"","verdict":""}]
            if a.demo else list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8"))) if a.csv_file else p.error("give a CSV file or --demo"))
    bad = 0
    for r in rows:
        missing = [f for f in ("approved","evidence","verdict") if not str(r.get(f,"")).strip()]
        if missing: print(f"GAP {r.get('task','?')}: missing {', '.join(missing)}"); bad += 1
    print(f"{bad} incomplete delegation(s) of {len(rows)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
