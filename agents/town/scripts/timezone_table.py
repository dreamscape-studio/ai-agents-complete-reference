#!/usr/bin/env python3
"""Print a meeting time across time zones using zoneinfo.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    from zoneinfo import ZoneInfo
    p=argparse.ArgumentParser(description="Convert an ISO local time across zones")
    p.add_argument("--time",required=True,help="e.g. 2026-12-25T15:00")
    p.add_argument("--from-zone",default="UTC"); p.add_argument("--zones",nargs="+",default=["UTC","Europe/London","America/New_York"])
    a=p.parse_args(); base=datetime.fromisoformat(a.time).replace(tzinfo=ZoneInfo(a.from_zone))
    for z in a.zones:
        t=base.astimezone(ZoneInfo(z)); print(f"{z:25} {t:%Y-%m-%d %H:%M} UTC{t:%z}")


if __name__ == "__main__":
    main()
