#!/usr/bin/env python3
"""List deliverable files with sizes and SHA-256 hashes for handover."""
import argparse,sys

import hashlib,os
def main():
    p=argparse.ArgumentParser(description="Print a manifest of files under a directory with SHA-256 hashes.")
    p.add_argument("directory"); p.add_argument("--ext",default="",help="only this extension, e.g. .md")
    a=p.parse_args(); count=total=0
    for base,_,files in os.walk(a.directory):
        for fn in sorted(files):
            if a.ext and not fn.endswith(a.ext): continue
            path=os.path.join(base,fn); data=open(path,"rb").read()
            print(f"{hashlib.sha256(data).hexdigest()}  {len(data):>8}  {os.path.relpath(path,a.directory)}")
            count+=1; total+=len(data)
    print(f"files={count} bytes={total}",file=sys.stderr)
if __name__=="__main__": main()
