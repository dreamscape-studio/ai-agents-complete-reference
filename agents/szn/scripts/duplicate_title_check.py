#!/usr/bin/env python3
"""Find duplicate first-level headings in a markdown tree."""
import argparse, os, sys
from collections import defaultdict
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("directory")
    a=p.parse_args(); titles=defaultdict(list)
    for base,_,files in os.walk(a.directory):
        for name in files:
            if not name.endswith(".md"): continue
            path=os.path.join(base,name)
            for line in open(path,encoding="utf-8"):
                if line.startswith("# "):
                    titles[line[2:].strip().lower()].append(path); break
    dup={k:v for k,v in titles.items() if len(v)>1}
    for k,v in sorted(dup.items()): print(k,"->",", ".join(v))
    print(f"duplicate titles: {len(dup)}")
    return 1 if dup else 0
if __name__=="__main__": sys.exit(main())
