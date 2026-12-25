#!/usr/bin/env python3
"""Generate a markdown checklist from items.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It turns comma-separated items into checkbox lines with a title.
"""
import argparse

def run(args):
    print(f"# {args.title}")
    for item in args.items.split(","):
        print(f"- [ ] {item.strip()}")
    return 0

def main():
    p = argparse.ArgumentParser(description="Generate a markdown checklist from items. It turns comma-separated items into checkbox lines with a title.")
    p.add_argument("--title", required=True, help="checklist title")
    p.add_argument("--items", required=True, help="comma-separated items")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
