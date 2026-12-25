#!/usr/bin/env python3
"""Scan CSV events for overlaps and impossible same-person clashes.

CSV columns: title,start,end,who (ISO datetimes). Rebuilds, in a small
auditable form, the conflict warnings a family assistant once sent by
text before Ollie shut down on 2026-11-06. Stdlib only; no network.
"""
import argparse, csv
from datetime import datetime

EXAMPLE = [
    {"title": "School pickup", "start": "2026-12-26T15:00", "end": "2026-12-26T15:30", "who": "Parent A"},
    {"title": "Dentist", "start": "2026-12-26T15:15", "end": "2026-12-26T16:00", "who": "Parent A"},
    {"title": "Football", "start": "2026-12-26T17:30", "end": "2026-12-26T18:30", "who": "Parent B"},
]

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file", nargs="?", help="events CSV (default: illustrative example)")
    a = p.parse_args(argv)
    rows = list(csv.DictReader(open(a.csv_file, encoding="utf-8"))) if a.csv_file else EXAMPLE
    events = []
    for r in rows:
        events.append((datetime.fromisoformat(r["start"]), datetime.fromisoformat(r["end"]), r["title"], r.get("who", "?")))
    events.sort()
    conflicts = 0
    for i, (s1, e1, t1, w1) in enumerate(events):
        for s2, e2, t2, w2 in events[i + 1:]:
            if s2 >= e1:
                break
            kind = "SAME PERSON" if w1 == w2 else "household overlap"
            conflicts += 1
            print(f"{kind}: '{t1}' ({w1}, {s1}..{e1}) overlaps '{t2}' ({w2}, {s2}..{e2}) - decision needed")
    print(f"\n{len(events)} event(s), {conflicts} overlap(s). Travel time is not modelled; add buffers to events.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
