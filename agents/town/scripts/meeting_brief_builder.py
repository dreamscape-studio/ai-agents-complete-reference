#!/usr/bin/env python3
"""Build a meeting brief skeleton from JSON inputs.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="JSON file: title,when,attendees[],purpose,open_items[]")
    p.add_argument("json_file"); a=p.parse_args()
    d=json.load(open(a.json_file,encoding="utf-8"))
    print(f"# Brief: {d['title']}\nWhen: {d['when']}\nAttendees: {', '.join(d.get('attendees',[]))}")
    print(f"Purpose: {d.get('purpose','')}\nOpen commitments:")
    for x in d.get("open_items",[]): print(f"- {x}")
    print("Verify each fact against source mail/calendar/doc before the meeting.")


if __name__ == "__main__":
    main()
