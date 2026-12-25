#!/usr/bin/env python3
"""Echo a deadline in multiple timezones to prevent right-hour-wrong-zone errors.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,datetime
from zoneinfo import ZoneInfo
def main():
    p=argparse.ArgumentParser(description="Convert an ISO deadline between timezones, e.g. 2026-12-26T09:00 Europe/London America/New_York.")
    p.add_argument("deadline",help="ISO datetime, naive is read in the first zone")
    p.add_argument("zones",nargs="+",help="IANA zone names, first is the source zone")
    args=p.parse_args(); dt=datetime.datetime.fromisoformat(args.deadline)
    if dt.tzinfo is None: dt=dt.replace(tzinfo=ZoneInfo(args.zones[0]))
    for z in args.zones: print(f"{z}: {dt.astimezone(ZoneInfo(z)).isoformat()}")
if __name__=="__main__": main()
