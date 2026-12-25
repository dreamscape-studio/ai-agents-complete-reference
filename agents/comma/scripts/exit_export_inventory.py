#!/usr/bin/env python3
"""Inventory an export directory with sizes and SHA-256 hashes.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,os,hashlib
def main():
    p=argparse.ArgumentParser(description="List export files with size and sha256, so an exit export can be verified later.")
    p.add_argument("directory"); args=p.parse_args(); total=0; count=0
    for dp,_,files in os.walk(args.directory):
        for fn in sorted(files):
            path=os.path.join(dp,fn); data=open(path,"rb").read(); count+=1; total+=len(data)
            print(f"{os.path.relpath(path,args.directory)} {len(data)}B sha256={hashlib.sha256(data).hexdigest()[:16]}...")
    print(f"files={count} total_bytes={total}")
if __name__=="__main__": main()
