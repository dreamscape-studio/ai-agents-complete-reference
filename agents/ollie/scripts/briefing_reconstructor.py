#!/usr/bin/env python3
"""Reconstruct a shared family morning briefing from JSON.

Input JSON: {"date": "...", "events": [{"time","title","who","where"}],
"deadlines": [{"title","due","owner"}], "meals": {"dinner": "..."},
"open_asks": ["..."]}. Without a file, uses an illustrative example.
This replaces, in household-owned form, the briefing Ollie sent before
its 2026-11-06 shutdown. Standard library only.
"""
import argparse, json

EXAMPLE = {
    "date": "2026-12-26",
    "events": [
        {"time": "08:10", "title": "School drop-off", "who": "Parent B", "where": "Main gate"},
        {"time": "17:30", "title": "Football practice", "who": "Parent A collects", "where": "North field"},
    ],
    "deadlines": [{"title": "Permission form", "due": "today 15:00", "owner": "Parent A"}],
    "meals": {"dinner": "Pasta, salad; defrost sauce at lunch"},
    "open_asks": ["Who can cover Thursday pickup?"],
}

def render(d):
    lines = [f"Family briefing - {d.get('date', 'today')}", "", "Today:"]
    for e in sorted(d.get("events", []), key=lambda x: x.get("time", "")):
        lines.append(f"  {e.get('time','--:--')}  {e.get('title','?')} ({e.get('who','?')}) @ {e.get('where','?')}")
    if not d.get("events"):
        lines.append("  (no events supplied - check source calendars before trusting this)")
    lines += ["", "Deadlines:"]
    lines += [f"  {x.get('title','?')} - due {x.get('due','?')}, owner {x.get('owner','UNASSIGNED')}" for x in d.get("deadlines", [])] or ["  none"]
    if d.get("meals"):
        lines += ["", "Meals:"] + [f"  {k}: {v}" for k, v in d["meals"].items()]
    if d.get("open_asks"):
        lines += ["", "Open asks:"] + [f"  - {x}" for x in d["open_asks"]]
    return "\n".join(lines)

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("json_file", nargs="?", help="briefing JSON file (default: illustrative example)")
    a = p.parse_args(argv)
    data = json.load(open(a.json_file, encoding="utf-8")) if a.json_file else EXAMPLE
    print(render(data))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
