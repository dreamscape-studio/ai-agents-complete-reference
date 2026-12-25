#!/usr/bin/env python3
"""Show the next occurrences of a simple routine like 'weekdays 07:00' or 'mon,wed 18:30'."""
import argparse
from datetime import datetime, timedelta
DAYS = {"mon":0,"tue":1,"wed":2,"thu":3,"fri":4,"sat":5,"sun":6}
def parse(spec):
    parts = spec.strip().lower().split()
    if len(parts) != 2:
        raise ValueError("expected '<days> <HH:MM>', e.g. 'weekdays 07:00'")
    days_part, time_part = parts
    if days_part == "weekdays": days = {0,1,2,3,4}
    elif days_part == "daily": days = set(range(7))
    elif days_part == "weekends": days = {5,6}
    else: days = {DAYS[d] for d in days_part.split(",")}
    hour, minute = (int(x) for x in time_part.split(":"))
    return days, hour, minute
def next_runs(spec, count, start=None):
    days, hour, minute = parse(spec)
    now = start or datetime.now()
    runs, day = [], now.date()
    while len(runs) < count:
        cand = datetime(day.year, day.month, day.day, hour, minute)
        if day.weekday() in days and cand > now:
            runs.append(cand)
        day += timedelta(days=1)
    return runs
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("spec", help="e.g. 'weekdays 07:00' or 'mon,wed,fri 18:30'")
    p.add_argument("--count", type=int, default=5)
    a = p.parse_args()
    for run in next_runs(a.spec, a.count):
        print(run.strftime("%Y-%m-%d %a %H:%M"))
    print("Confirm the time zone in your text to Doti; this tool uses local time.")
if __name__ == "__main__":
    main()
