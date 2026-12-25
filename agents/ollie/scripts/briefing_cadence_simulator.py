#!/usr/bin/env python3
"""Simulate briefing/alert volume under different cadences.

Estimates interruptions per week and assistant replies per month for
daily vs weekday briefings plus alert types, so a family can set an
alert budget. Historical context: Ollie's replies were metered before
its 2026-11-06 shutdown, which taxed chatty use. Stdlib only.
"""
import argparse

def simulate(briefings_per_week, alerts_per_day, members):
    interruptions = briefings_per_week + alerts_per_day * 7
    replies_month = round((briefings_per_week * 4.33) + alerts_per_day * 30)
    return interruptions, replies_month, interruptions * members

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--alerts-per-day", type=float, default=2.0)
    p.add_argument("--members", type=int, default=2, help="people receiving each briefing/alert")
    a = p.parse_args(argv)
    for label, bpw in [("Daily briefing", 7), ("Weekday briefing", 5), ("Twice-weekly briefing", 2)]:
        inter, replies, person_hits = simulate(bpw, a.alerts_per_day, a.members)
        print(f"{label:22} interruptions/week={inter:5.1f}  replies/month~{replies:4d}  person-interruptions/week={person_hits:5.1f}")
    print("\nDemote informational items into the briefing; reserve interruptions for same-day decisions.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
