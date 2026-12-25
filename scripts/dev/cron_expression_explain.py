#!/usr/bin/env python3
# cron_expression_explain.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 cron_expression_explain.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Explain the five fields of a cron expression in plain words.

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

FIELDS = ["minute (0-59)", "hour (0-23)", "day of month (1-31)", "month (1-12)",
          "day of week (0-6, Sunday=0)"]
def describe(value):
    if value == "*":
        return "every value"
    if value.startswith("*/"):
        return "every %s" % value[2:]
    if "-" in value:
        lo, hi = value.split("-", 1)
        return "from %s to %s" % (lo, hi)
    if "," in value:
        return "at " + ", ".join(value.split(","))
    return "at %s" % value
def run(a):
    parts = a.expression.split()
    if len(parts) != 5:
        raise SystemExit("error: expected 5 cron fields, got %d" % len(parts))
    return "\n".join("%s: %s (%s)" % (FIELDS[i], describe(parts[i]), parts[i]) for i in range(5))

def main():
    p = argparse.ArgumentParser(description='Explain the five fields of a cron expression in plain words.')
    p.add_argument("expression", help="Cron expression, e.g. '30 9 * * 1-5'")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
