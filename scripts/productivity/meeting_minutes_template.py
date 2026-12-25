#!/usr/bin/env python3
# meeting_minutes_template.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 meeting_minutes_template.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Generate a Markdown meeting-minutes template.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    attendees = [x.strip() for x in a.attendees.split(",") if x.strip()]
    lines = ["# %s" % a.title, "", "Date: %s" % (a.date or "(fill in)"), "",
             "## Attendees", ""]
    lines += ["- " + name for name in attendees] or ["- (fill in)"]
    lines += ["", "## Discussion", "", "- ", "", "## Decisions", "", "- ", "",
              "## Action items", "", "- [ ] (owner) task", ""]
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Generate a Markdown meeting-minutes template.')
    p.add_argument("--title", default="Meeting", help="Meeting title")
    p.add_argument("--date", default="", help="Date text, e.g. 2026-01-15")
    p.add_argument("--attendees", default="", help="Comma-separated attendee names")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
