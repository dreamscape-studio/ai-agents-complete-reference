#!/usr/bin/env python3
"""Check relative Markdown links inside agents/town resolve to files.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


import os,re
def main():
    p=argparse.ArgumentParser(description="Check relative .md links under a directory")
    p.add_argument("directory",nargs="?",default="."); a=p.parse_args(); bad=0; checked=0
    for root,_,files in os.walk(a.directory):
        for fn in files:
            if not fn.endswith(".md"): continue
            path=os.path.join(root,fn); text=open(path,encoding="utf-8").read()
            for target in re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)",text):
                if target.startswith("http"): continue
                checked+=1
                if not os.path.exists(os.path.normpath(os.path.join(root,target))):
                    print("BROKEN",path,"->",target); bad+=1
    print(f"checked {checked} relative links, {bad} broken"); sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
