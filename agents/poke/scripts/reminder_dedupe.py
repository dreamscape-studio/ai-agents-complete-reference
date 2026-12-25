#!/usr/bin/env python3
"""Remove duplicate reminder lines (case/space-insensitive), keep first order."""
import argparse, sys

def dedupe(lines):
    seen, out = set(), []
    for line in lines:
        key = " ".join(line.strip().lower().split())
        if key and key not in seen:
            seen.add(key); out.append(line.strip())
    return out

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", nargs="?", help="text file, one reminder per line (default: stdin)")
    a = p.parse_args()
    text = open(a.file, encoding="utf-8").read() if a.file else sys.stdin.read()
    for line in dedupe(text.splitlines()): print(line)

if __name__ == "__main__": main()
