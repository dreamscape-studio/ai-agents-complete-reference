#!/usr/bin/env python3
"""Expand a weekly recurring event and flag stale series.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="Expand a weekly series: --start YYYY-MM-DD --weeks N --title TEXT. Flags series running over 26 weeks for review.")
    p.add_argument("--start", default="2026-12-28"); p.add_argument("--weeks", type=int, default=6)
    p.add_argument("--title", default="Weekly standup")
    p.add_argument("--demo", action="store_true", help="run with built-in sample values")
    a = p.parse_args(); start = date.fromisoformat(a.start)
    for i in range(a.weeks):
        print(f"{start + timedelta(weeks=i)}  {a.title}  occurrence {i+1}")
    if a.weeks > 26: print("REVIEW: series over 26 weeks; confirm purpose, owner and agenda still exist.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
