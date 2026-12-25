#!/usr/bin/env python3
# Booking window planner - Validate a seating window and draft the booking request message.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
from datetime import datetime
def parse(t):
    return datetime.strptime(t, "%H:%M")
def main():
    p = argparse.ArgumentParser(description="Plan a restaurant booking window and draft the Instinct request.")
    p.add_argument("--date", required=True, help="Booking date, e.g. 2026-12-26")
    p.add_argument("--earliest", required=True, help="Earliest seating HH:MM")
    p.add_argument("--latest", required=True, help="Latest seating HH:MM")
    p.add_argument("--party", type=int, default=2, help="Party size")
    p.add_argument("--ceiling", default="", help="Per-person ceiling including deposit")
    a = p.parse_args()
    try:
        start, end = parse(a.earliest), parse(a.latest)
        datetime.strptime(a.date, "%Y-%m-%d")
    except ValueError as e:
        print("Invalid date or time: " + str(e), file=sys.stderr); return 2
    width = (end - start).seconds // 60
    if width <= 0:
        print("Latest must be after earliest.", file=sys.stderr); return 2
    print(f"Window: {a.date} {a.earliest}-{a.latest} ({width} minutes), party of {a.party}")
    if width < 60: print("Warning: windows under an hour often fail; widen if you can.")
    msg = f"Book a table for {a.party} on {a.date} between {a.earliest} and {a.latest}."
    if a.ceiling: msg += f" Ceiling {a.ceiling} per person including any deposit."
    msg += " Show me the option before confirming; send the confirmation reference and cancellation terms once booked."
    print("\nMessage to send:\n" + msg)
    return 0
if __name__ == "__main__": sys.exit(main())
