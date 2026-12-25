#!/usr/bin/env python3
"""Convert a local datetime between IANA timezones (stdlib zoneinfo)."""
import argparse
from datetime import datetime
from zoneinfo import ZoneInfo

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--when", required=True, help="YYYY-MM-DD HH:MM")
    p.add_argument("--from-zone", required=True, help="e.g. Europe/London")
    p.add_argument("--to-zone", required=True, help="e.g. America/New_York")
    a = p.parse_args()
    dt = datetime.strptime(a.when, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(a.from_zone))
    out = dt.astimezone(ZoneInfo(a.to_zone))
    print(out.strftime("%Y-%m-%d %H:%M %Z"))

if __name__ == "__main__": main()
