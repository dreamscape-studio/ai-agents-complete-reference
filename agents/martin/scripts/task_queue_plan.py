#!/usr/bin/env python3
"""Order a task queue for a two-slot plan limit.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="Order tasks CSV (task,deadline,minutes,urgent) into slots; default 2 slots like Martin Basic documented limit.")
    p.add_argument("csv_file", nargs="?"); p.add_argument("--demo", action="store_true")
    p.add_argument("--slots", type=int, default=2)
    a = p.parse_args()
    rows = ([{"task":"Triage inbox","deadline":"2026-12-26","minutes":"20","urgent":"yes"},
             {"task":"Research tools","deadline":"2026-12-30","minutes":"90","urgent":"no"},
             {"task":"Draft replies","deadline":"2026-12-26","minutes":"30","urgent":"no"}]
            if a.demo else list(csv.DictReader(open(a.csv_file, newline="", encoding="utf-8"))) if a.csv_file else p.error("give a CSV file or --demo"))
    ordered = sorted(rows, key=lambda r: (0 if str(r.get("urgent","")).lower() in ("yes","true","1") else 1, r["deadline"], int(r["minutes"])))
    for i, r in enumerate(ordered):
        lane = f"slot {i+1}" if i < a.slots else "queued"
        print(f"{lane:8} {r['task']} (deadline {r['deadline']}, {r['minutes']} min)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
