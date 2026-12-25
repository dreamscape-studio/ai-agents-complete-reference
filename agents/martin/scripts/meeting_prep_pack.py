#!/usr/bin/env python3
"""Render a five-line meeting prep sheet from JSON.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="Render meeting prep from JSON {meeting,attendees[],purpose,last_contact,commitments[],decision}.")
    p.add_argument("json_file", nargs="?"); p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    d = ({"meeting":"Client workshop 10:00 Europe/London","attendees":["Alex (client lead)","Sam (unknown role)"],
          "purpose":"Agree scope","last_contact":"Email 2026-12-22","commitments":["Send draft by Friday"],"decision":"Scope sign-off"}
         if a.demo else json.load(open(a.json_file, encoding="utf-8")) if a.json_file else p.error("give a JSON file or --demo"))
    print(f"# Prep: {d.get('meeting','?')}")
    print("Attendees: " + "; ".join(d.get("attendees", [])))
    print(f"Purpose: {d.get('purpose','?')}")
    print(f"Last contact: {d.get('last_contact','unknown')}")
    print("Open commitments: " + ("; ".join(d.get("commitments", [])) or "none recorded"))
    print(f"Decision needed: {d.get('decision','?')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
