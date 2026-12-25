#!/usr/bin/env python3
"""Build a capped morning brief from JSON.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="Build a morning brief from JSON {first_commitment,decisions[],overdue[],protect}. Decisions capped at 3.")
    p.add_argument("json_file", nargs="?"); p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    data = ({"first_commitment":"09:00 client call, prep contract","decisions":["Approve quote","Pick workshop date","Reply to landlord","Extra decision"],
             "overdue":["Alex quote 3d"],"protect":"Two focus hours before noon"}
            if a.demo else json.load(open(a.json_file, encoding="utf-8")) if a.json_file else p.error("give a JSON file or --demo"))
    print("# Morning brief")
    print(f"First commitment: {data.get('first_commitment','(none stated)')}")
    print("Decisions (max 3):")
    for d in data.get("decisions", [])[:3]: print(f"- {d}")
    if len(data.get("decisions", [])) > 3: print(f"- (+{len(data['decisions'])-3} deferred: briefing cap)")
    print("Overdue waiting-on:")
    for o in data.get("overdue", []): print(f"- {o}")
    print(f"Protect: {data.get('protect','(not stated)')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
