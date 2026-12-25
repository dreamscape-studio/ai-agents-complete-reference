#!/usr/bin/env python3
"""Summarise an exported Slack thread text file: speakers, questions, decision markers."""
import argparse,collections,re,sys
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("file",nargs="?")
    a=p.parse_args(); text=open(a.file,encoding="utf-8").read() if a.file else sys.stdin.read()
    speakers=collections.Counter(re.findall(r"^([A-Za-z][\w .-]{0,30}):",text,re.M))
    print("speakers:",dict(speakers))
    print("questions:",text.count("?"))
    for line in text.splitlines():
        if re.search(r"\b(decided|decision|approved|agreed):",line,re.I): print("DECISION:",line.strip())
    return 0
if __name__=="__main__": raise SystemExit(main())
