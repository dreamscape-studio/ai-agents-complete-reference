#!/usr/bin/env python3
"""Diff two memory-claim lists to see what the agent newly believes about you.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse
def load(fn): return {l.strip() for l in open(fn,encoding="utf-8") if l.strip()}
def main():
    p=argparse.ArgumentParser(description="Compare old and new memory claim files, one claim per line.")
    p.add_argument("old"); p.add_argument("new"); args=p.parse_args(); old,new=load(args.old),load(args.new)
    for c in sorted(new-old): print(f"ADDED: {c}")
    for c in sorted(old-new): print(f"REMOVED: {c}")
    print(f"added={len(new-old)} removed={len(old-new)} unchanged={len(old&new)}")
if __name__=="__main__": main()
