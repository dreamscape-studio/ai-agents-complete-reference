#!/usr/bin/env python3
"""Check relative markdown links under a directory resolve to files.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,os,re,sys
p=argparse.ArgumentParser(description="Verify relative .md links resolve")
p.add_argument("root"); a=p.parse_args(); bad=0; checked=0
for dp,_,fs in os.walk(a.root):
    for fn in fs:
        if not fn.endswith(".md"): continue
        path=os.path.join(dp,fn); text=open(path,encoding="utf-8").read()
        for link in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)",text):
            if link.startswith(("http://","https://","mailto:")): continue
            checked+=1
            if not os.path.exists(os.path.normpath(os.path.join(dp,link))):
                print(f"BROKEN {path}: {link}"); bad+=1
print(f"checked {checked} links, {bad} broken"); sys.exit(1 if bad else 0)
