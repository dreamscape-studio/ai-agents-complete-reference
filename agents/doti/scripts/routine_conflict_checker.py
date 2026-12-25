#!/usr/bin/env python3
"""Check routine times (name HH:MM duration_min per line) for overlaps."""
import argparse
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="lines: name HH:MM duration_minutes")
    a = p.parse_args()
    items = []
    for line in open(a.file, encoding="utf-8"):
        parts = line.split()
        if len(parts) != 3: continue
        name, start, dur = parts
        h, m = (int(x) for x in start.split(":"))
        items.append((h*60+m, h*60+m+int(dur), name))
    items.sort()
    conflicts = 0
    for (s1,e1,n1),(s2,e2,n2) in zip(items, items[1:]):
        if s2 < e1:
            print(f"OVERLAP: {n1} and {n2}"); conflicts += 1
    print("No overlaps." if not conflicts else f"{conflicts} overlap(s); stagger routine times.")
if __name__ == "__main__":
    main()
