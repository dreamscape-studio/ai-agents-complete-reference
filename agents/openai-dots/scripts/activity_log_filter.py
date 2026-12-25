#!/usr/bin/env python3
"""Filter an exported activity log by keyword.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It prints lines containing a keyword, case-insensitive, with line numbers.
"""
import argparse

def run(args):
    with open(args.file, encoding="utf-8") as fh:
        for i, line in enumerate(fh, 1):
            if args.keyword.lower() in line.lower():
                print(f"{i}: {line.rstrip()}")
    return 0

def main():
    p = argparse.ArgumentParser(description="Filter an exported activity log by keyword. It prints lines containing a keyword, case-insensitive, with line numbers.")
    p.add_argument("--file", required=True, help="log text file")
    p.add_argument("--keyword", required=True, help="keyword to match")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
