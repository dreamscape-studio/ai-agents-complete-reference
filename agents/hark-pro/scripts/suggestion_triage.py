#!/usr/bin/env python3
"""Triage exported Action Button suggestions by consequence keywords.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
GROUPS={"money":["pay","price","buy","refund","renew","bill"],"people":["message","reply","email","call","invite"],"deadlines":["deadline","expires","due","closing","today"]}
def main():
    p=argparse.ArgumentParser(description="Group suggestion lines into money/people/deadlines/curiosity")
    p.add_argument("file"); a=p.parse_args(); out={k:[] for k in list(GROUPS)+["curiosity"]}
    for line in open(a.file,encoding="utf-8"):
        s=line.strip()
        if not s: continue
        placed=False
        for g,words in GROUPS.items():
            if any(w in s.lower() for w in words): out[g].append(s); placed=True; break
        if not placed: out["curiosity"].append(s)
    for g,items in out.items():
        print(f"## {g} ({len(items)})"); [print("- "+i) for i in items]
    return 0
if __name__=="__main__": sys.exit(main())
