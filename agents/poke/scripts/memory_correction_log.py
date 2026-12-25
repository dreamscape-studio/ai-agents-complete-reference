#!/usr/bin/env python3
"""Diff two memory lists (one fact per line): added, removed, kept."""
import argparse

def load(path):
    return {l.strip() for l in open(path, encoding="utf-8") if l.strip()}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("old", help="previous memory list")
    p.add_argument("new", help="current memory list")
    a = p.parse_args()
    old, new = load(a.old), load(a.new)
    for item in sorted(new - old): print(f"+ {item}")
    for item in sorted(old - new): print(f"- {item}")
    print(f"kept: {len(old & new)}")

if __name__ == "__main__": main()
