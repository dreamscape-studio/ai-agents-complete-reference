#!/usr/bin/env python3
# daily_journal_template.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 daily_journal_template.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Generate a Markdown daily-journal entry template for a date.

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
    return "\n".join(["# %s" % a.date, "", "## Top 3 priorities", "", "1. ", "2. ", "3. ", "",
                      "## Notes", "", "- ", "", "## Gratitude", "", "- ", "",
                      "## Tomorrow", "", "- [ ] ", ""])

def main():
    p = argparse.ArgumentParser(description='Generate a Markdown daily-journal entry template for a date.')
    p.add_argument("--date", required=True, help="Date, YYYY-MM-DD")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
