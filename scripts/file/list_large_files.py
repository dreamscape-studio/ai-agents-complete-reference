#!/usr/bin/env python3
# list_large_files.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 list_large_files.py DIRECTORY [--min-mb 10] [--limit 50]
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, os, sys
def main():
    p=argparse.ArgumentParser(description="List large files under a directory (read-only).")
    p.add_argument("directory"); p.add_argument("--min-mb",type=float,default=10); p.add_argument("--limit",type=int,default=50)
    a=p.parse_args(); threshold=a.min_mb*1024*1024; rows=[]
    for root,dirs,files in os.walk(a.directory):
        dirs.sort()
        for name in files:
            path=os.path.join(root,name)
            try: size=os.path.getsize(path)
            except OSError: continue
            if size>=threshold: rows.append((size,path))
    for size,path in sorted(rows,reverse=True)[:a.limit]:
        print(f"{size/1024/1024:.2f} MB\t{path}")
    print(f"# {len(rows)} file(s) at or above {a.min_mb} MB",file=sys.stderr)
if __name__=="__main__": main()
