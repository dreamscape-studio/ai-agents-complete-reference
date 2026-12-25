#!/usr/bin/env python3
"""Check a data export for expected family-workflow categories.

Ollie's shutdown notice (service closed 2026-11-06) promised data export by text; its exact scope is
NOT VERIFIED in this reference. This tool searches an export text file for
category keywords and reports present/partial/absent so gaps become
reconstruction tasks. Standard library only.
"""
import argparse, re

CATEGORIES = {
    "contacts/people": ["contact", "grandma", "grandpa", "caregiver", "pickup"],
    "school/routines": ["school", "term", "dismissal", "routine", "homework"],
    "reminders/deadlines": ["remind", "deadline", "due", "form", "payment"],
    "meals/groceries": ["meal", "dinner", "grocery", "recipe", "pantry"],
    "calendar/events": ["calendar", "appointment", "event", "practice", "meeting"],
    "preferences/memory": ["prefer", "allergy", "favourite", "favorite", "usually"],
}
EXAMPLE = "Reminder: school form due Friday. Dinner: pasta. Pickup by grandma."

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("export_file", nargs="?", help="export text file (default: tiny illustrative example)")
    a = p.parse_args(argv)
    text = open(a.export_file, encoding="utf-8", errors="replace").read() if a.export_file else EXAMPLE
    low = text.lower()
    absent = []
    for cat, words in CATEGORIES.items():
        hits = [w for w in words if re.search(r"\b" + re.escape(w), low)]
        status = "present" if len(hits) >= 2 else "partial" if hits else "ABSENT"
        if status == "ABSENT":
            absent.append(cat)
        print(f"{status:7} {cat:22} matched: {', '.join(hits) or '-'}")
    print("\nAbsent categories are reconstruction tasks, not proof the data never existed.")
    if absent:
        print("Reconstruct from family recollection, calendars, and inbox:", ", ".join(absent))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
