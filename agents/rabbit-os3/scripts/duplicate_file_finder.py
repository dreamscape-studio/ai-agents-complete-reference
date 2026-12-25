#!/usr/bin/env python3
"""Report duplicate files by hash in a folder; deletes nothing.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, hashlib, os, sys
from collections import defaultdict
def digest(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(65536),b""): h.update(chunk)
    return h.hexdigest()
def main():
    p=argparse.ArgumentParser(description="Find duplicate files by hash (report only)"); p.add_argument("directory"); a=p.parse_args()
    groups=defaultdict(list)
    for root,_,files in os.walk(a.directory):
        for f in files:
            path=os.path.join(root,f); groups[digest(path)].append(path)
    dups={k:v for k,v in groups.items() if len(v)>1}
    for paths in dups.values(): print("duplicates:"); [print("  ",x) for x in paths]
    print(f"{len(dups)} duplicate group(s); nothing deleted")
    return 0
if __name__=="__main__": sys.exit(main())
