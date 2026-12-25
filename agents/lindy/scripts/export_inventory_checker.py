#!/usr/bin/env python3
"""Inventory a directory tree for exit readiness: file counts by extension."""
import argparse,collections,os
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("directory")
    a=p.parse_args(); counts=collections.Counter(); total=0
    for root,dirs,files in os.walk(a.directory):
        for fn in files:
            counts[os.path.splitext(fn)[1] or "(none)"]+=1; total+=1
    for ext,n in counts.most_common(): print(ext,n)
    print(f"total {total} file(s); confirm routines, confirmations, and registers are included")
    return 0
if __name__=="__main__": raise SystemExit(main())
