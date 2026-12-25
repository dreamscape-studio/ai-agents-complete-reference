#!/usr/bin/env python3
"""Deduplicate reminder lines, keeping first occurrence and reporting drops.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,sys
p=argparse.ArgumentParser(description="Deduplicate reminder lines from a file or stdin")
p.add_argument("file",nargs="?",default="-")
a=p.parse_args()
lines=(sys.stdin if a.file=="-" else open(a.file)).read().splitlines()
seen=set(); kept=[]
for ln in lines:
    k=" ".join(ln.lower().split())
    if k and k not in seen: seen.add(k); kept.append(ln)
print("\n".join(kept))
print(f"# kept {len(kept)} of {len([l for l in lines if l.strip()])}",file=sys.stderr)
