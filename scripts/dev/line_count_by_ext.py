#!/usr/bin/env python3
# line_count_by_ext.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 line_count_by_ext.py DIRECTORY
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, collections, os
SKIP={".git","node_modules","__pycache__",".venv"}
def main():
    p=argparse.ArgumentParser(description="Count text lines grouped by file extension (read-only).")
    p.add_argument("directory"); a=p.parse_args(); lines=collections.Counter(); files=collections.Counter()
    for root,dirs,names in os.walk(a.directory):
        dirs[:]=[d for d in dirs if d not in SKIP]
        for name in names:
            ext=os.path.splitext(name)[1].lower() or "(none)"
            try: count=sum(1 for _ in open(os.path.join(root,name),encoding="utf-8"))
            except (OSError,UnicodeDecodeError): continue
            lines[ext]+=count; files[ext]+=1
    for ext,count in lines.most_common(): print(f"{ext}\t{files[ext]} file(s)\t{count} line(s)")
if __name__=="__main__": main()
