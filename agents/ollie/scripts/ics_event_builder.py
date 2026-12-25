#!/usr/bin/env python3
"""Build an .ics calendar file from CSV events.

CSV columns: title,start,end,location,description (ISO datetimes, local
naive times are emitted as floating times). Useful when flyer/PDF details
that once went to a text assistant must become household-owned calendar
events after Ollie's 2026-11-06 shutdown. Stdlib only.
"""
import argparse, csv, sys
from datetime import datetime

EXAMPLE = [{"title": "School concert", "start": "2026-12-26T18:00", "end": "2026-12-26T19:00",
            "location": "School hall", "description": "Bring recorder; doors 17:40"}]

def esc(s):
    return (s or "").replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")

def fmt(dt):
    return datetime.fromisoformat(dt).strftime("%Y%m%dT%H%M%S")

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file", nargs="?", help="events CSV (default: illustrative example)")
    p.add_argument("-o", "--output", help="write .ics here instead of stdout")
    a = p.parse_args(argv)
    rows = list(csv.DictReader(open(a.csv_file, encoding="utf-8"))) if a.csv_file else EXAMPLE
    out = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//ollie-migration-reference//EN"]
    for i, r in enumerate(rows, 1):
        out += ["BEGIN:VEVENT", f"UID:migration-{i}@household.local",
                f"DTSTART:{fmt(r['start'])}", f"DTEND:{fmt(r['end'])}",
                f"SUMMARY:{esc(r['title'])}"]
        if r.get("location"): out.append(f"LOCATION:{esc(r['location'])}")
        if r.get("description"): out.append(f"DESCRIPTION:{esc(r['description'])}")
        out.append("END:VEVENT")
    out.append("END:VCALENDAR")
    text = "\r\n".join(out) + "\r\n"
    if a.output:
        open(a.output, "w", encoding="utf-8", newline="").write(text)
        print(f"wrote {len(rows)} event(s) to {a.output}", file=sys.stderr)
    else:
        sys.stdout.write(text)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
