#!/usr/bin/env python3
"""Count triage buckets from 'bucket<TAB>subject' lines. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,sys
from collections import Counter
def main():
    p=argparse.ArgumentParser(description="Count reply/read/ignore buckets in stdin triage output.")
    p.parse_args(); c=Counter()
    for line in sys.stdin:
        if "\t" in line: c[line.split("\t")[0].strip()]+=1
    for k in sorted(c): print(k,c[k])
    print("total",sum(c.values())); return 0
if __name__=="__main__": raise SystemExit(main())
