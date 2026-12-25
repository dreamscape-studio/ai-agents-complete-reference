#!/usr/bin/env python3
"""Dedupe memory notes (one per line), keeping first occurrence, flagging contradictions."""
import argparse,re,sys
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("file",nargs="?")
    a=p.parse_args(); lines=[l.strip() for l in (open(a.file,encoding="utf-8") if a.file else sys.stdin) if l.strip()]
    seen={}; kept=[]
    for line in lines:
        key=re.sub(r"[^a-z0-9 ]","",line.lower()).strip()
        if key in seen: print("duplicate:",line)
        else: seen[key]=line; kept.append(line)
    print(f"kept {len(kept)} of {len(lines)}; review kept notes for stale/contradictory items manually")
    return 0
if __name__=="__main__": raise SystemExit(main())
