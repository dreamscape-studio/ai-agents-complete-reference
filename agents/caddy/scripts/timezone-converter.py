#!/usr/bin/env python3
"""Convert a local datetime between IANA timezones. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse
from datetime import datetime
from zoneinfo import ZoneInfo
def main():
    p=argparse.ArgumentParser(description="Convert 'YYYY-MM-DD HH:MM' from one IANA timezone to another.")
    p.add_argument("when"); p.add_argument("from_tz"); p.add_argument("to_tz"); a=p.parse_args()
    dt=datetime.strptime(a.when,"%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(a.from_tz))
    print(dt.astimezone(ZoneInfo(a.to_tz)).isoformat()); return 0
if __name__=="__main__": raise SystemExit(main())
