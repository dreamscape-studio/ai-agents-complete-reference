#!/usr/bin/env python3
"""Deduplicate task lines case-insensitively, keeping first occurrence. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description="Remove duplicate stdin task lines (case/space-insensitive).")
    p.parse_args(); seen=set()
    for line in sys.stdin:
        key=" ".join(line.lower().split())
        if key and key not in seen: seen.add(key); print(line.strip())
    return 0
if __name__=="__main__": raise SystemExit(main())
