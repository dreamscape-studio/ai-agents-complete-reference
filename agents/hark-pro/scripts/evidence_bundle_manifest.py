#!/usr/bin/env python3
"""Create a SHA-256 manifest of local evidence files (confirmations, receipts).

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,hashlib,os,sys
def main():
    p=argparse.ArgumentParser(description="Hash evidence files so later tampering/loss is detectable")
    p.add_argument("files",nargs="+"); a=p.parse_args()
    for f in a.files:
        h=hashlib.sha256()
        with open(f,"rb") as fh:
            for chunk in iter(lambda: fh.read(65536),b""): h.update(chunk)
        print(f"{h.hexdigest()}  {f}  {os.path.getsize(f)} bytes")
    return 0
if __name__=="__main__": sys.exit(main())
