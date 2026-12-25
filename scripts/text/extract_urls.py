#!/usr/bin/env python3
# extract_urls.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 extract_urls.py FILE
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, re
URL=re.compile(r"https?://[^\s<>\"')\]]+")
def main():
    p=argparse.ArgumentParser(description="Extract URLs from a local text file. Fetches nothing.")
    p.add_argument("file"); a=p.parse_args()
    text=open(a.file,encoding="utf-8",errors="replace").read()
    for url in sorted(set(u.rstrip(".,;:") for u in URL.findall(text))): print(url)
if __name__=="__main__": main()
