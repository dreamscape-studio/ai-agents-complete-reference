#!/usr/bin/env python3
"""Compute hours left before a booking free-cancellation deadline.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
from datetime import datetime,timezone
def main():
    p=argparse.ArgumentParser(description="Hours until a cancellation deadline (ISO 8601 with offset)")
    p.add_argument("--deadline",required=True,help="e.g. 2027-01-10T18:00:00+02:00")
    p.add_argument("--warn-hours",type=float,default=24)
    a=p.parse_args(); dl=datetime.fromisoformat(a.deadline)
    if dl.tzinfo is None: print("deadline needs a timezone offset"); return 2
    left=(dl-datetime.now(timezone.utc)).total_seconds()/3600
    print(f"deadline={dl.isoformat()} hours_left={left:.1f}")
    print("EXPIRED" if left<0 else "WARNING: inside warn window" if left<=a.warn_hours else "OK")
    return 0
if __name__=="__main__": sys.exit(main())
