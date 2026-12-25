#!/usr/bin/env python3
# file_extensions_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 file_extensions_report.py DIRECTORY
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, collections, os
def main():
    p=argparse.ArgumentParser(description="Count files and bytes by extension (read-only).")
    p.add_argument("directory"); a=p.parse_args(); counts=collections.Counter(); sizes=collections.Counter()
    for root,dirs,files in os.walk(a.directory):
        for name in files:
            ext=os.path.splitext(name)[1].lower() or "(none)"; counts[ext]+=1
            try: sizes[ext]+=os.path.getsize(os.path.join(root,name))
            except OSError: pass
    for ext,count in counts.most_common():
        print(f"{ext}\t{count}\t{sizes[ext]} bytes")
if __name__=="__main__": main()
