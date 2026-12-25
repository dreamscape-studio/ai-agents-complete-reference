#!/usr/bin/env python3
"""Show a booking time window in two timezones to prevent date errors.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
from datetime import datetime
from zoneinfo import ZoneInfo
def main():
    p=argparse.ArgumentParser(description="Convert an ISO time between IANA timezones")
    p.add_argument("--time",required=True,help="e.g. 2027-03-01T09:30")
    p.add_argument("--from-tz",required=True); p.add_argument("--to-tz",required=True)
    a=p.parse_args(); dt=datetime.fromisoformat(a.time).replace(tzinfo=ZoneInfo(a.from_tz))
    print(f"{dt.isoformat()} ({a.from_tz}) = {dt.astimezone(ZoneInfo(a.to_tz)).isoformat()} ({a.to_tz})")
    return 0
if __name__=="__main__": sys.exit(main())
