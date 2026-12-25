#!/usr/bin/env python3
# Calendar conflict finder - Find overlapping events before a reschedule creates a double-booking.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def mins(t):
    h, m = t.split(":"); return int(h) * 60 + int(m)
def main():
    p = argparse.ArgumentParser(description="Find calendar overlaps among events on one day.")
    p.add_argument("--event", action="append", required=True, metavar="NAME:HH:MM:HH:MM",
                   help="Repeat per event, e.g. --event 'dentist:09:00:09:45'")
    a = p.parse_args()
    rows = []
    for raw in a.event:
        name, start, end = raw.rsplit(":", 2)
        # start/end were HH:MM, so rsplit split inside them; rebuild from parts
        parts = raw.split(":")
        name = ":".join(parts[:-4]); start = parts[-4] + ":" + parts[-3]; end = parts[-2] + ":" + parts[-1]
        rows.append((name, mins(start), mins(end), start, end))
    rows.sort(key=lambda r: r[1])
    conflicts = 0
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            if rows[j][1] < rows[i][2]:
                print(f"CONFLICT: {rows[i][0]} {rows[i][3]}-{rows[i][4]} overlaps {rows[j][0]} {rows[j][3]}-{rows[j][4]}")
                conflicts += 1
    if not conflicts: print("No overlaps. Still confirm attendee acceptances after any move.")
    return 1 if conflicts else 0
if __name__ == "__main__": sys.exit(main())
