#!/usr/bin/env python3
# word_frequency.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 word_frequency.py FILE [--top 30]
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, collections, re
def main():
    p=argparse.ArgumentParser(description="Most frequent words in a UTF-8 text file.")
    p.add_argument("file"); p.add_argument("--top",type=int,default=30); a=p.parse_args()
    text=open(a.file,encoding="utf-8",errors="replace").read().lower()
    words=re.findall(r"[a-z0-9']+",text)
    for word,count in collections.Counter(words).most_common(a.top):
        print(f"{count}\t{word}")
if __name__=="__main__": main()
