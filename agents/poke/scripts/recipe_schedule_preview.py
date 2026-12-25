#!/usr/bin/env python3
"""Preview next run dates for a daily or weekly Recipe schedule."""
import argparse
from datetime import date, timedelta

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--every", choices=["daily", "weekly"], default="daily")
    p.add_argument("--time", default="08:00", help="HH:MM")
    p.add_argument("--count", type=int, default=7)
    p.add_argument("--from-date", help="YYYY-MM-DD (default today)")
    a = p.parse_args()
    start = date.fromisoformat(a.from_date) if a.from_date else date.today()
    step = timedelta(days=1 if a.every == "daily" else 7)
    for i in range(a.count):
        print(f"{start + step * i} {a.time}")

if __name__ == "__main__": main()
