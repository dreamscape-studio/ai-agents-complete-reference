#!/usr/bin/env python3
"""Missed Item Audit — Fambot family-logistics utility.

Compare expected items with digest lines to find misses and extras
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 missed_item_audit.py --help
"""
import argparse, re
def norm(s): return re.sub(r"[^a-z0-9]+"," ",s.lower()).strip()
def load(path):
    return {norm(l):l.strip() for l in open(path,encoding="utf-8") if l.strip()}
def main():
    p=argparse.ArgumentParser(description="Compare expected items with digest lines; report misses and extras (normalised text match).")
    p.add_argument("expected",help="text file, one expected item per line")
    p.add_argument("digest",help="text file, one digest line per line")
    a=p.parse_args(); exp,dig=load(a.expected),load(a.digest)
    misses=[exp[k] for k in exp if k not in dig]
    extras=[dig[k] for k in dig if k not in exp]
    print(f"expected {len(exp)}, digest {len(dig)}, matched {len(exp)-len(misses)}")
    for m in misses: print("MISS:",m)
    for x in extras: print("EXTRA (check false alarm):",x)
if __name__=="__main__": main()
