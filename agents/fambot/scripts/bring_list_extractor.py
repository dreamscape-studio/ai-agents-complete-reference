#!/usr/bin/env python3
"""Bring List Extractor — Fambot family-logistics utility.

Pull bring, wear, and pack lines out of saved school email text
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 bring_list_extractor.py --help
"""
import argparse, re, sys
KEYS=("bring","pack","wear","lunch","kit","library book","permission slip","costume","instrument","snack","water bottle")
def main():
    p=argparse.ArgumentParser(description="Extract bring/wear/pack sentences from saved school email text.")
    p.add_argument("file",help="text file or - for stdin"); a=p.parse_args()
    text=sys.stdin.read() if a.file=="-" else open(a.file,encoding="utf-8").read()
    sentences=re.split(r"(?<=[.!?])\s+|\n+",text)
    hits=[s.strip() for s in sentences if any(k in s.lower() for k in KEYS) and s.strip()]
    for h in hits: print("-",h)
    print(f"# {len(hits)} bring-item sentence(s)")
if __name__=="__main__": main()
