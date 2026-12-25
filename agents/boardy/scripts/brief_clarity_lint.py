#!/usr/bin/env python3
"""Flag vague words and missing sections in an ask brief file.

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Flag vague words and missing sections in an ask brief file.")
    p.add_argument("file");a=p.parse_args();text=open(a.file,encoding="utf-8").read();low=text.lower()
    vague=[w for w in ("synergy","disruptive","world-class","anyone","everyone","somehow") if w in low]
    missing=[s for s in ("fit","not a fit","private","timezone") if s not in low]
    print("words=",len(text.split()));print("vague=",",".join(vague) or "none");print("missing=",",".join(missing) or "none")

if __name__=="__main__":
    main()
