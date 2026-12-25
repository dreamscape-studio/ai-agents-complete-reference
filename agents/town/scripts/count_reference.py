#!/usr/bin/env python3
"""Count Town reference files by category for README measured counts.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


import os
def main():
    p=argparse.ArgumentParser(description="Count files per category under agents/town")
    p.add_argument("directory",nargs="?",default="."); a=p.parse_args(); total=0
    for name in sorted(os.listdir(a.directory)):
        path=os.path.join(a.directory,name)
        if os.path.isdir(path):
            n=sum(len(files) for _,_,files in os.walk(path)); total+=n; print(f"{name}: {n}")
    top=sum(1 for f in os.listdir(a.directory) if os.path.isfile(os.path.join(a.directory,f)))
    print(f"top-level pages: {top}\ntotal files: {total+top}")


if __name__ == "__main__":
    main()
