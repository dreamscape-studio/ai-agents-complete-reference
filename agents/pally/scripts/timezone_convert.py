#!/usr/bin/env python3
"""Pally reference helper: Convert a time between timezones for calendar briefs while travelling (standard library zoneinfo).

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Convert a time between timezones for calendar briefs while travelling (standard library zoneinfo).")
    p.add_argument('--time',required=True,help='ISO datetime');p.add_argument('--from-zone',required=True);p.add_argument('--to-zone',required=True)
    a = p.parse_args()
    from datetime import datetime;from zoneinfo import ZoneInfo;t=datetime.fromisoformat(a.time).replace(tzinfo=ZoneInfo(a.from_zone));print(t.astimezone(ZoneInfo(a.to_zone)).isoformat())


if __name__ == "__main__":
    main()
