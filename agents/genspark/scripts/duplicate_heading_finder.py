#!/usr/bin/env python3
"""Find repeated headings across Markdown deliverables."""
import argparse,sys

import collections,os
def main():
    p=argparse.ArgumentParser(description="Report Markdown headings that repeat within or across files.")
    p.add_argument("directory"); a=p.parse_args(); seen=collections.defaultdict(list)
    for base,_,files in os.walk(a.directory):
        for fn in files:
            if not fn.endswith(".md"): continue
            path=os.path.join(base,fn)
            for line in open(path,encoding="utf-8"):
                if line.startswith("#"): seen[line.strip().lower()].append(path)
    dups={h:v for h,v in seen.items() if len(v)>1}
    for h,v in sorted(dups.items()): print(f"{h} x{len(v)}")
    print(f"duplicate_headings={len(dups)}",file=sys.stderr)
if __name__=="__main__": main()
