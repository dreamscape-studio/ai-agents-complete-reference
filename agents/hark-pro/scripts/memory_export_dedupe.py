#!/usr/bin/env python3
"""Deduplicate exported memory facts and flag inferred items for review.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
def main():
    p=argparse.ArgumentParser(description="Dedupe memory fact lines; flag inferred ones")
    p.add_argument("file"); a=p.parse_args(); seen=set(); kept=[]; dup=0
    for line in open(a.file,encoding="utf-8"):
        s=line.strip()
        if not s: continue
        key=s.lower().rstrip(".")
        if key in seen: dup+=1; continue
        seen.add(key); kept.append(s)
    for s in kept: print(("[INFERRED? REVIEW] " if "infer" in s.lower() else "")+s)
    print(f"# kept={len(kept)} duplicates_removed={dup}",file=sys.stderr); return 0
if __name__=="__main__": sys.exit(main())
