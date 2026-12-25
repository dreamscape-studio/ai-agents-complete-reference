#!/usr/bin/env python3
# slugify_text.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 slugify_text.py "My Title Here"
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, re, unicodedata
def slugify(text):
    text=unicodedata.normalize("NFKD",text).encode("ascii","ignore").decode()
    return re.sub(r"[^a-z0-9]+","-",text.lower()).strip("-") or "untitled"
def main():
    p=argparse.ArgumentParser(description="Turn text into a URL slug.")
    p.add_argument("text",nargs="+"); a=p.parse_args(); print(slugify(" ".join(a.text)))
if __name__=="__main__": main()
