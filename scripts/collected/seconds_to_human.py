#!/usr/bin/env python3
# seconds_to_human.py
# Source: lucasayres/python-tools (tools/seconds_to_human.py)
# Author: Lucas Ayres
# Licence: MIT
# Source URL: https://github.com/lucasayres/python-tools/blob/HEAD/tools/seconds_to_human.py
# Usage: python3 seconds_to_human.py 90061
# Adaptation: CLI wrapper around the source function.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse, sys
UNITS = (("week", 60*60*24*7), ("day", 60*60*24), ("hour", 60*60), ("min", 60), ("sec", 1))
def seconds_to_human(seconds):
    if seconds == 0:
        return "0 sec"
    parts = []
    for name, size in UNITS:
        qty, seconds = divmod(seconds, size)
        if qty:
            parts.append("%d %s" % (qty, name))
    return ", ".join(parts)
def main():
    p = argparse.ArgumentParser(description="Convert seconds to a human-readable duration.")
    p.add_argument("value", type=int); a = p.parse_args()
    if a.value < 0:
        sys.exit("error: value must be >= 0")
    print(seconds_to_human(a.value))
if __name__ == "__main__":
    main()
