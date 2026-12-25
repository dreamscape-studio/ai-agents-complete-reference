#!/usr/bin/env python3
"""Propose clean filenames for deliverables (dry run, renames nothing)."""
import argparse,sys

import os,re
def clean(name):
    stem,ext=os.path.splitext(name)
    stem=re.sub(r"[^a-z0-9]+","-",stem.lower()).strip("-")
    return (stem or "file")+ext.lower()
def main():
    p=argparse.ArgumentParser(description="Print proposed normalised filenames; never renames anything.")
    p.add_argument("directory"); a=p.parse_args()
    for fn in sorted(os.listdir(a.directory)):
        new=clean(fn)
        if new!=fn: print(f"{fn} -> {new}")
if __name__=="__main__": main()
