#!/usr/bin/env python3
"""Diff two Custom Rules files line by line.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It unified diff of old and new rules so changes need explicit approval.
"""
import argparse

import difflib
def run(args):
    old = open(args.old, encoding="utf-8").read().splitlines()
    new = open(args.new, encoding="utf-8").read().splitlines()
    print("\n".join(difflib.unified_diff(old, new, "old", "new", lineterm="")))
    return 0

def main():
    p = argparse.ArgumentParser(description="Diff two Custom Rules files line by line. It unified diff of old and new rules so changes need explicit approval.")
    p.add_argument("--old", required=True, help="old rules file")
    p.add_argument("--new", required=True, help="new rules file")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
