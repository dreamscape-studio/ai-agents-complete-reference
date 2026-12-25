#!/usr/bin/env python3
"""Check whether a time falls inside quiet hours.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def parse_t(s):
    h, m = s.split(":"); return time(int(h), int(m))
def inside(t, start, end):
    return start <= t < end if start <= end else t >= start or t < end
def main():
    p = argparse.ArgumentParser(description="Check a time against quiet hours, overnight windows supported. --at 23:30 --start 22:00 --end 07:00")
    p.add_argument("--at", default="23:30"); p.add_argument("--start", default="22:00"); p.add_argument("--end", default="07:00")
    p.add_argument("--demo", action="store_true", help="run with built-in sample values")
    a = p.parse_args()
    quiet = inside(parse_t(a.at), parse_t(a.start), parse_t(a.end))
    print(f"{a.at} is {'INSIDE' if quiet else 'outside'} quiet hours {a.start}-{a.end}: {'no proactive contact' if quiet else 'proactive contact allowed'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
