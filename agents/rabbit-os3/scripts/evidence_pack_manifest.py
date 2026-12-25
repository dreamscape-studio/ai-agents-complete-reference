#!/usr/bin/env python3
"""Hash files in an evidence folder into a manifest (read-only).

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, hashlib, os, sys
def digest(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(65536),b""): h.update(chunk)
    return h.hexdigest()
def main():
    p=argparse.ArgumentParser(description="Build a SHA-256 manifest of an evidence folder"); p.add_argument("directory"); a=p.parse_args()
    count=0
    for root,_,files in os.walk(a.directory):
        for f in sorted(files):
            path=os.path.join(root,f); print(f"{digest(path)}  {os.path.relpath(path,a.directory)}"); count+=1
    print(f"{count} file(s) hashed",file=sys.stderr)
    return 0
if __name__=="__main__": sys.exit(main())
