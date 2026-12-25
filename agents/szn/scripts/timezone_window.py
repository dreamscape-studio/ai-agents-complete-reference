#!/usr/bin/env python3
"""Convert a local datetime between IANA timezones using zoneinfo.
Example: timezone_window.py 2026-12-26T15:00 Europe/London America/New_York"""
import argparse, sys
from datetime import datetime
from zoneinfo import ZoneInfo
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("datetime",help="YYYY-MM-DDTHH:MM")
    p.add_argument("from_zone"); p.add_argument("to_zone")
    a=p.parse_args()
    dt=datetime.fromisoformat(a.datetime).replace(tzinfo=ZoneInfo(a.from_zone))
    print(dt.strftime("%Y-%m-%d %H:%M %Z"),"->",
          dt.astimezone(ZoneInfo(a.to_zone)).strftime("%Y-%m-%d %H:%M %Z"))
    return 0
if __name__=="__main__": sys.exit(main())
