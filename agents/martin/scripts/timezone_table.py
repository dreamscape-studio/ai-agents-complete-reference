#!/usr/bin/env python3
"""Show one instant in several timezones.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


from zoneinfo import ZoneInfo
def main():
    p = argparse.ArgumentParser(description="Convert a local time to several zones. Example: --time 2026-12-26T09:00 --from Europe/London --zones America/New_York,Asia/Dubai")
    p.add_argument("--time", default="2026-12-26T09:00"); p.add_argument("--from", dest="src", default="Europe/London")
    p.add_argument("--zones", default="America/New_York,Asia/Dubai,UTC")
    p.add_argument("--demo", action="store_true", help="run with built-in sample values")
    a = p.parse_args()
    base = datetime.fromisoformat(a.time).replace(tzinfo=ZoneInfo(a.src))
    print(f"{base:%Y-%m-%d %H:%M} {a.src}")
    for z in [x.strip() for x in a.zones.split(",") if x.strip()]:
        local = base.astimezone(ZoneInfo(z))
        flag = "  <-- outside 08:00-19:00" if local.hour < 8 or local.hour >= 19 else ""
        print(f"{local:%Y-%m-%d %H:%M} {z}{flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
