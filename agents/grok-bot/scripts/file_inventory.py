"""Inventory a folder tree: file count, sizes, and duplicate content hashes. Read-only."""
import argparse, hashlib, os, sys
from collections import defaultdict
def main():
    p=argparse.ArgumentParser(description="Inventory files under a directory (read-only).")
    p.add_argument("directory"); p.add_argument("--duplicates",action="store_true",help="hash files and report duplicates")
    a=p.parse_args(); total=0; count=0; by_hash=defaultdict(list)
    for base,_,files in os.walk(a.directory):
        for fn in files:
            path=os.path.join(base,fn); size=os.path.getsize(path); total+=size; count+=1
            if a.duplicates and size>0:
                h=hashlib.sha256(open(path,"rb").read()).hexdigest(); by_hash[h].append(path)
    print(f"{count} files, {total:,} bytes under {a.directory}")
    for paths in by_hash.values():
        if len(paths)>1: print("DUPLICATES: "+" | ".join(paths))
    return 0
if __name__=="__main__": sys.exit(main())
