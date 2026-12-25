#!/usr/bin/env python3
# Timezone converter for travel times - Convert a time between UTC offsets so arrival promises stay honest.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
from datetime import datetime, timedelta
def main():
    p = argparse.ArgumentParser(description="Convert a clock time between UTC offsets (travel notifications, deadlines).")
    p.add_argument("--time", required=True, help="Time HH:MM in the source zone")
    p.add_argument("--from-offset", type=float, required=True, help="Source UTC offset in hours, e.g. 2 or -5")
    p.add_argument("--to-offset", type=float, required=True, help="Target UTC offset in hours")
    p.add_argument("--label", default="converted time", help="What the time refers to")
    a = p.parse_args()
    base = datetime.strptime(a.time, "%H:%M")
    shifted = base + timedelta(hours=a.to_offset - a.from_offset)
    day = ""
    if shifted.day != base.day: day = " (next day)" if shifted > base else " (previous day)"
    print(f"{a.label}: {a.time} UTC{a.from_offset:+g} = {shifted.strftime('%H:%M')} UTC{a.to_offset:+g}{day}")
    print("State the timezone in every travel message; bare times cause missed pickups.")
    return 0
if __name__ == "__main__": sys.exit(main())
