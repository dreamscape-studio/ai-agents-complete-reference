#!/usr/bin/env python3
# checksum_files.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 checksum_files.py FILE [FILE ...]
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, hashlib
def digest(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda: f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()
def main():
    p=argparse.ArgumentParser(description="SHA-256 checksum for each file (sha256sum-compatible output).")
    p.add_argument("files",nargs="+"); a=p.parse_args()
    for path in a.files: print(f"{digest(path)}  {path}")
if __name__=="__main__": main()
