#!/usr/bin/env python3
"""Merge grocery list text files into one deduplicated list.

Each input line is an item, optionally 'item xN'. Names are normalised
(lowercase, trimmed) so 'Milk' and 'milk x2' merge. Helps a household
keep one canonical list after its text assistant closed (Ollie,
2026-11-06). Without files, merges an illustrative pair. Stdlib only.
"""
import argparse, re
from collections import Counter

EXAMPLE = [["milk", "eggs x2", "pasta"], ["Milk x1", "spinach", "eggs"]]

def parse(lines):
    counts = Counter()
    for line in lines:
        line = line.strip().lstrip("-* ").lower()
        if not line:
            continue
        m = re.match(r"^(.*?)\s*x\s*(\d+)$", line)
        if m:
            counts[m.group(1).strip()] += int(m.group(2))
        else:
            counts[line] += 1
    return counts

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("files", nargs="*", help="grocery list text files (default: illustrative example)")
    a = p.parse_args(argv)
    groups = [open(f, encoding="utf-8").read().splitlines() for f in a.files] or EXAMPLE
    total = Counter()
    for g in groups:
        total.update(parse(g))
    for item in sorted(total):
        print(f"- {item}" + (f" x{total[item]}" if total[item] > 1 else ""))
    print(f"\n{len(total)} distinct item(s) from {len(groups)} list(s). Keep one canonical list from now on.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
