#!/usr/bin/env python3
"""Check relative Markdown links under a directory resolve (read-only).

Unofficial helper for the Boardy reference. Local only: no network,
no credentials, no destructive actions. Checked 2026-12-25.
"""
import argparse, csv, json, os, re
from collections import Counter
from datetime import date

def main():
    p=argparse.ArgumentParser(description="Check relative Markdown links under a directory resolve (read-only).")
    p.add_argument("directory");a=p.parse_args();bad=0;checked=0
    for root,_,files in os.walk(a.directory):
        for f in files:
            if not f.endswith(".md"): continue
            path=os.path.join(root,f);text=open(path,encoding="utf-8").read()
            for target in re.findall(r"\]\(([^)]+)\)",text):
                if target.startswith(("http","mailto:","#")): continue
                checked+=1;dest=os.path.normpath(os.path.join(root,target.split("#")[0]))
                if not os.path.exists(dest): bad+=1;print("BROKEN",path,"->",target)
    print(f"checked={checked} broken={bad}")

if __name__=="__main__":
    main()
