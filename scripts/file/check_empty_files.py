#!/usr/bin/env python3
# check_empty_files.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 check_empty_files.py DIRECTORY
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, os
def main():
    p=argparse.ArgumentParser(description="List zero-byte files (read-only).")
    p.add_argument("directory"); a=p.parse_args(); count=0
    for root,dirs,files in os.walk(a.directory):
        dirs.sort()
        for name in sorted(files):
            path=os.path.join(root,name)
            try:
                if os.path.getsize(path)==0: print(path); count+=1
            except OSError: pass
    print(f"# {count} empty file(s)")
if __name__=="__main__": main()
