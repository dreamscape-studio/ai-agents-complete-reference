#!/usr/bin/env python3
"""Build a dated migration plan after the Ollie shutdown (2026-11-06).

Given a start date, emits phased tasks with due dates: preserve, export,
revoke, rebuild, trial, review. Standard library only; no network.
"""
import argparse
from datetime import date, timedelta

PHASES = [
    (0, "Preserve", "Save old briefing/thread examples and the farewell notice"),
    (1, "Preserve", "Inventory family workflows with owners and criticality"),
    (2, "Export", "Request/collect the promised data export; log what arrived"),
    (3, "Export", "Audit export completeness; write gaps as reconstruction tasks"),
    (5, "Secure", "Revoke email/calendar grants at each provider; verify a week later"),
    (7, "Secure", "Check subscription refund against statements"),
    (10, "Rebuild", "Rebuild top deadline alerts and the shared briefing"),
    (14, "Rebuild", "Move grocery list and meal rotations to household-owned homes"),
    (21, "Trial", "Trial any replacement read-only on real schedules"),
    (35, "Review", "Post-migration review against the original inventory"),
]

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--start", default=date.today().isoformat(), help="start date YYYY-MM-DD (default today)")
    p.add_argument("--format", choices=["text", "markdown"], default="text")
    a = p.parse_args(argv)
    start = date.fromisoformat(a.start)
    if a.format == "markdown":
        print("| Due | Phase | Task |\n|---|---|---|")
        for off, phase, task in PHASES:
            print(f"| {start + timedelta(days=off)} | {phase} | {task} |")
    else:
        for off, phase, task in PHASES:
            print(f"{start + timedelta(days=off)}  [{phase}] {task}")
    print("\nNote: Ollie is closed; no step messages the old service expecting a live reply beyond any export route the farewell notice described (scope NOT VERIFIED).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
