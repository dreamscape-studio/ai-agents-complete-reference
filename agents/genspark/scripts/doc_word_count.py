#!/usr/bin/env python3
"""Word and reading-time counts for documents and dictation."""
import argparse,sys

import re
def main():
    p=argparse.ArgumentParser(description="Count words, sentences and reading minutes in text files.")
    p.add_argument("files",nargs="+"); p.add_argument("--wpm",type=int,default=200)
    a=p.parse_args()
    for f in a.files:
        text=open(f,encoding="utf-8").read(); words=len(re.findall(r"\S+",text))
        print(f"{f}: words={words} sentences={text.count('.')+text.count('!')+text.count('?')} reading_minutes={words/a.wpm:.1f}")
if __name__=="__main__": main()
