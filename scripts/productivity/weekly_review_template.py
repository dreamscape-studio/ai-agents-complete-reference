#!/usr/bin/env python3
# weekly_review_template.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 weekly_review_template.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Generate a Markdown weekly-review template for a week starting date.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
from datetime import datetime, timedelta

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    try:
        start = datetime.strptime(a.week_start, "%Y-%m-%d").date()
    except ValueError:
        raise SystemExit("error: --week-start must be YYYY-MM-DD")
    end = start + timedelta(days=6)
    lines = ["# Weekly review: %s to %s" % (start.isoformat(), end.isoformat()), "",
             "## Wins", "", "- ", "", "## Lessons", "", "- ", "",
             "## Open loops", "", "- [ ] ", "", "## Next week priorities", "",
             "1. ", "2. ", "3. ", ""]
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Generate a Markdown weekly-review template for a week starting date.')
    p.add_argument("--week-start", required=True, help="Monday of the week, YYYY-MM-DD")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
