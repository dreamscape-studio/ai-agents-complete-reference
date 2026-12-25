#!/usr/bin/env python3
# rename_preview.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 rename_preview.py DIRECTORY
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, os, re
def clean(name):
    stem,ext=os.path.splitext(name)
    stem=re.sub(r"[^A-Za-z0-9._-]+","-",stem.strip().lower()).strip("-.")
    return (stem or "file")+ext.lower()
def main():
    p=argparse.ArgumentParser(description="Preview tidy lowercase filenames. Changes nothing.")
    p.add_argument("directory"); a=p.parse_args()
    for name in sorted(os.listdir(a.directory)):
        new=clean(name)
        if new!=name: print(f"{name} -> {new}")
if __name__=="__main__": main()
