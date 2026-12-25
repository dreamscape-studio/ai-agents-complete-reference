#!/usr/bin/env python3
"""Extract reminder-like lines from saved message text.

Scans a text file (or an illustrative example) for lines containing
remind/alert/due/before and prints them as candidate rules to rebuild
after Ollie's 2026-11-06 shutdown. A human must add recipient and lead
time; extraction alone is not a working reminder. Stdlib only.
"""
import argparse, re

PATTERN = re.compile(r"\b(remind|reminder|alert|due|deadline|before|pickup|form)\b", re.I)
EXAMPLE = """Morning briefing: school at 8:10.
Reminder: permission form due Friday, sign before Thursday.
Dinner is pasta.
Alert: dentist appointment moved to 3 pm, leave 30 minutes before.
"""

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("text_file", nargs="?", help="saved thread/export text (default: illustrative example)")
    a = p.parse_args(argv)
    text = open(a.text_file, encoding="utf-8", errors="replace").read() if a.text_file else EXAMPLE
    found = 0
    for i, line in enumerate(text.splitlines(), 1):
        if PATTERN.search(line) and line.strip():
            found += 1
            print(f"line {i}: {line.strip()}")
            print("   -> rebuild as: trigger=?, lead time=?, recipient=?, acknowledgement=?")
    print(f"\n{found} candidate reminder line(s). Deduplicate, assign owners, and test each rebuilt rule once.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
