#!/usr/bin/env python3
"""Find near-duplicate task lines in a text file (overlapping skills/routines)."""
import argparse,re,sys
def norm(s): return set(re.findall(r"[a-z0-9]+",s.lower()))
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("file",nargs="?")
    p.add_argument("--threshold",type=float,default=0.7)
    a=p.parse_args(); lines=[l.strip() for l in (open(a.file,encoding="utf-8") if a.file else sys.stdin) if l.strip()]
    pairs=0
    for i in range(len(lines)):
        for j in range(i+1,len(lines)):
            x,y=norm(lines[i]),norm(lines[j])
            if x and y and len(x&y)/len(x|y)>=a.threshold:
                pairs+=1; print(f"similar: {lines[i]!r} ~ {lines[j]!r}")
    print(f"{pairs} near-duplicate pair(s)"); return 0
if __name__=="__main__": raise SystemExit(main())
