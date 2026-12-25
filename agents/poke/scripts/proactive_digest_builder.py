#!/usr/bin/env python3
"""Group notes (priority|text per line) into a decisions-first digest."""
import argparse, sys
from collections import defaultdict

ORDER = ["decision", "deadline", "fyi"]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", nargs="?", help="lines like 'decision|Approve invoice' (default stdin)")
    a = p.parse_args()
    text = open(a.file, encoding="utf-8").read() if a.file else sys.stdin.read()
    groups = defaultdict(list)
    for line in text.splitlines():
        if "|" in line:
            kind, item = line.split("|", 1)
            groups[kind.strip().lower()].append(item.strip())
    for kind in ORDER + [k for k in groups if k not in ORDER]:
        if groups.get(kind):
            print(f"## {kind.title()}")
            for item in groups[kind]: print(f"- {item}")

if __name__ == "__main__": main()
