#!/usr/bin/env python3
"""Plan recurring watch times without collisions.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It lists watch names with interval hours and flags identical start hours.
"""
import argparse

def run(args):
    seen = {}
    for item in args.watch:
        name, _, hour = item.partition("@")
        seen.setdefault(hour, []).append(name)
    for hour, names in sorted(seen.items()):
        flag = " COLLISION" if len(names) > 1 else ""
        print(f"{hour}:00 -> {', '.join(names)}{flag}")
    return 0

def main():
    p = argparse.ArgumentParser(description="Plan recurring watch times without collisions. It lists watch names with interval hours and flags identical start hours.")
    p.add_argument("--watch", action="append", required=True, help="watch as name@hour, repeatable")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
