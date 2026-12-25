#!/usr/bin/env python3
"""Digest Item Extractor — Fambot family-logistics utility.

Classify lines of a saved evening plan into do, bring, and coming-up items with any dates found
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 digest_item_extractor.py --help
"""
import argparse, re, sys
DATE=re.compile(r"\b(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}(?:/\d{2,4})?)\b")
def classify(line):
    low=line.lower()
    if any(k in low for k in ("bring","pack","wear","lunch","kit","book")): return "bring"
    if any(k in low for k in ("sign","rsvp","reply","pay","submit","return","book a","register")): return "do"
    return "coming-up"
def main():
    p=argparse.ArgumentParser(description="Classify saved evening-plan lines into do, bring, and coming-up, extracting dates.")
    p.add_argument("file",help="text file with one digest item per line, or - for stdin")
    a=p.parse_args()
    text=sys.stdin.read() if a.file=="-" else open(a.file,encoding="utf-8").read()
    groups={"do":[],"bring":[],"coming-up":[]}
    for line in text.splitlines():
        line=line.strip(" -\t")
        if not line: continue
        dates=", ".join(DATE.findall(line)) or "no date found"
        groups[classify(line)].append(f"{line}  [{dates}]")
    for name in ("do","bring","coming-up"):
        print(f"## {name} ({len(groups[name])})")
        for item in groups[name]: print("-",item)
if __name__=="__main__": main()
