#!/usr/bin/env python3
# bytes_to_human.py
# Source: lucasayres/python-tools (tools/bytes_to_human.py)
# Author: Lucas Ayres
# Licence: MIT
# Source URL: https://github.com/lucasayres/python-tools/blob/HEAD/tools/bytes_to_human.py
# Usage: python3 bytes_to_human.py 1536 [more numbers...]
# Adaptation: CLI wrapper around the source function.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse, sys
def bytes_to_human(n):
    suffix = "B"
    for unit in ["", "K", "M", "G", "T", "P", "E", "Z"]:
        if abs(n) < 1024.0:
            return "%3.1f%s%s" % (n, unit, suffix)
        n /= 1024.0
    return "%.1f%s%s" % (n, "Y", suffix)
def main():
    p = argparse.ArgumentParser(description="Convert byte counts to human-readable form.")
    p.add_argument("values", nargs="+", type=float)
    for v in p.parse_args().values:
        print(bytes_to_human(v))
if __name__ == "__main__":
    main()
