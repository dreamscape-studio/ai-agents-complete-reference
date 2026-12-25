#!/usr/bin/env python3
"""Track migration progress by phase from a CSV task list.

CSV columns: phase,task,status (done/doing/todo/blocked),owner.
Prints per-phase completion and lists blocked items first, because a
blocked export or revocation is the real migration risk after a
shutdown such as Ollie's on 2026-11-06. Stdlib only.
"""
import argparse, csv
from collections import defaultdict

EXAMPLE = [
    {"phase": "Preserve", "task": "Save briefing examples", "status": "done", "owner": "Parent A"},
    {"phase": "Export", "task": "Collect data export", "status": "blocked", "owner": "Parent B"},
    {"phase": "Secure", "task": "Revoke calendar grant", "status": "doing", "owner": "Parent A"},
    {"phase": "Rebuild", "task": "Deadline alerts", "status": "todo", "owner": "Parent B"},
]

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file", nargs="?", help="tasks CSV (default: illustrative example)")
    a = p.parse_args(argv)
    rows = list(csv.DictReader(open(a.csv_file, encoding="utf-8"))) if a.csv_file else EXAMPLE
    blocked = [r for r in rows if r.get("status") == "blocked"]
    if blocked:
        print("BLOCKED (handle first):")
        for r in blocked:
            print(f"  [{r['phase']}] {r['task']} - owner {r.get('owner','?')}")
        print()
    phases = defaultdict(lambda: [0, 0])
    for r in rows:
        phases[r["phase"]][1] += 1
        if r.get("status") == "done":
            phases[r["phase"]][0] += 1
    for phase in phases:
        done, total = phases[phase]
        bar = "#" * round(done / total * 20) if total else ""
        print(f"{phase:10} {done}/{total} done  [{bar:<20}]")
    done = sum(1 for r in rows if r.get("status") == "done")
    print(f"\nOverall: {done}/{len(rows)} done ({done / len(rows) * 100:.0f}%)." if rows else "No tasks.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
