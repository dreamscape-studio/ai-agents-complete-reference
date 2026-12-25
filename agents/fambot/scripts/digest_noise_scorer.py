#!/usr/bin/env python3
"""Digest Noise Scorer — Fambot family-logistics utility.

Score a saved digest for repeated lines and already-done items
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 digest_noise_scorer.py --help
"""
import argparse, sys
from collections import Counter
def main():
    p=argparse.ArgumentParser(description="Score digest noise: repeated lines and lines marked done/checked.")
    p.add_argument("file",help="text file, one digest line per row, or - for stdin"); a=p.parse_args()
    text=sys.stdin.read() if a.file=="-" else open(a.file,encoding="utf-8").read()
    lines=[l.strip().lower() for l in text.splitlines() if l.strip()]
    if not lines: print("empty digest"); return
    counts=Counter(lines); repeats=sum(c-1 for c in counts.values() if c>1)
    done=sum(1 for l in lines if any(k in l for k in ("done","checked","completed","handled")))
    print(f"lines: {len(lines)}")
    print(f"repeated lines: {repeats} ({repeats/len(lines):.0%})")
    print(f"already-done lines: {done} ({done/len(lines):.0%})")
    print(f"noise score: {(repeats+done)/len(lines):.0%} (lower is better; deadline items should never be suppressed)")
    for line,c in counts.most_common():
        if c>1: print(f"  x{c} {line}")
if __name__=="__main__": main()
