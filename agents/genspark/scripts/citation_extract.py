#!/usr/bin/env python3
"""Extract URLs from Markdown deliverables, grouped by file."""
import argparse,sys

import os,re,collections
URL=re.compile(r"https?://[^\s)\]>]+")
def main():
    p=argparse.ArgumentParser(description="Extract and count URLs in Markdown files.")
    p.add_argument("paths",nargs="+",help="files or directories")
    a=p.parse_args(); seen=collections.Counter()
    def scan(path):
        for url in URL.findall(open(path,encoding="utf-8",errors="ignore").read()):
            seen[url.rstrip(".,;")]+=1; print(f"{path}\t{url}")
    for path in a.paths:
        if os.path.isdir(path):
            for base,_,files in os.walk(path):
                for fn in files:
                    if fn.endswith(".md"): scan(os.path.join(base,fn))
        else: scan(path)
    print(f"unique_urls={len(seen)} total={sum(seen.values())}",file=sys.stderr)
if __name__=="__main__": main()
