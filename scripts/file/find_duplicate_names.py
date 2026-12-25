#!/usr/bin/env python3
# find_duplicate_names.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 find_duplicate_names.py DIRECTORY
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, collections, os
def main():
    p=argparse.ArgumentParser(description="Find duplicate file basenames (read-only).")
    p.add_argument("directory"); a=p.parse_args(); groups=collections.defaultdict(list)
    for root,dirs,files in os.walk(a.directory):
        dirs.sort()
        for name in files: groups[name].append(os.path.join(root,name))
    found=0
    for name in sorted(groups):
        if len(groups[name])>1:
            found+=1; print(name)
            for path in sorted(groups[name]): print(f"  {path}")
    print(f"# {found} duplicated name(s)")
if __name__=="__main__": main()
