#!/usr/bin/env python3
"""Lint Custom Rules text for missing approval gates.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It checks whether rules mention sending, spending, deleting, and sharing gates.
"""
import argparse

def run(args):
    text = open(args.file, encoding="utf-8").read().lower() if args.file else args.text.lower()
    gates = ["send", "spend", "delete", "share", "approve", "block"]
    missing = [g for g in gates if g not in text]
    print("gates present:", ", ".join(g for g in gates if g not in missing) or "none")
    print("gates missing:", ", ".join(missing) or "none")
    return 1 if missing else 0

def main():
    p = argparse.ArgumentParser(description="Lint Custom Rules text for missing approval gates. It checks whether rules mention sending, spending, deleting, and sharing gates.")
    p.add_argument("--text", default="", help="rules text to lint")
    p.add_argument("--file", default="", help="read rules from a file instead")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
