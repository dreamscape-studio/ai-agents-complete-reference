#!/usr/bin/env python3
# srt_shift.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 srt_shift.py FILE.srt SECONDS > shifted.srt
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, re, sys
TS=re.compile(r"(\d+):(\d+):(\d+),(\d+)")
def shift(match,delta):
    h,m,s,ms=(int(x) for x in match.groups())
    total=max(0,((h*3600+m*60+s)*1000+ms)+int(round(delta*1000)))
    h,rem=divmod(total,3600000); m,rem=divmod(rem,60000); s,ms=divmod(rem,1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
def main():
    p=argparse.ArgumentParser(description="Shift SRT subtitle timestamps by SECONDS (may be negative).")
    p.add_argument("file"); p.add_argument("seconds",type=float); a=p.parse_args()
    text=open(a.file,encoding="utf-8-sig",errors="replace").read()
    sys.stdout.write(TS.sub(lambda m: shift(m,a.seconds),text))
if __name__=="__main__": main()
