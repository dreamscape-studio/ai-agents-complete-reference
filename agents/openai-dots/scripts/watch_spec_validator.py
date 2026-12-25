#!/usr/bin/env python3
"""Validate a recurring watch specification.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It checks trigger, schedule, silence rule, report format, review date present.
"""
import argparse

def run(args):
    text = open(args.file, encoding="utf-8").read().lower()
    need = ["trigger", "schedule", "silence", "report", "review"]
    missing = [n for n in need if n not in text]
    print("missing:", ", ".join(missing) or "none")
    return 1 if missing else 0

def main():
    p = argparse.ArgumentParser(description="Validate a recurring watch specification. It checks trigger, schedule, silence rule, report format, review date present.")
    p.add_argument("--file", required=True, help="watch specification file")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
