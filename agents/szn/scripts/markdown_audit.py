#!/usr/bin/env python3
"""Audit markdown files under a directory for minimum word count."""
import argparse, os, sys
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory"); p.add_argument("--min-words",type=int,default=120)
    a=p.parse_args(); thin=0; total=0
    for base,_,files in os.walk(a.directory):
        for name in sorted(files):
            if not name.endswith(".md"): continue
            total+=1
            words=len(open(os.path.join(base,name),encoding="utf-8").read().split())
            if words<a.min_words:
                print(f"THIN {words} {os.path.join(base,name)}"); thin+=1
    print(f"files: {total} thin: {thin}")
    return 1 if thin else 0
if __name__=="__main__": sys.exit(main())
