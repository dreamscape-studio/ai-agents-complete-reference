#!/usr/bin/env python3
# timezone_convert.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 timezone_convert.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert a local datetime between IANA time zones (offline tz database).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    try:
        naive = datetime.strptime(a.datetime, "%Y-%m-%d %H:%M")
    except ValueError:
        raise SystemExit("error: --datetime must be 'YYYY-MM-DD HH:MM'")
    try:
        source = naive.replace(tzinfo=ZoneInfo(a.from_zone))
        target = source.astimezone(ZoneInfo(a.to_zone))
    except ZoneInfoNotFoundError as e:
        raise SystemExit("error: unknown time zone: %s" % e)
    return "%s %s = %s %s" % (a.datetime, a.from_zone,
                              target.strftime("%Y-%m-%d %H:%M"), a.to_zone)

def main():
    p = argparse.ArgumentParser(description='Convert a local datetime between IANA time zones (offline tz database).')
    p.add_argument("--datetime", required=True, help="Local datetime 'YYYY-MM-DD HH:MM'")
    p.add_argument("--from-zone", required=True, help="Source zone, e.g. Africa/Cairo")
    p.add_argument("--to-zone", required=True, help="Target zone, e.g. Europe/London")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
