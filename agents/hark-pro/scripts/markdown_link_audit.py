#!/usr/bin/env python3
"""Audit relative markdown links in a folder tree (local files only).

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,os,re,sys
def main():
    p=argparse.ArgumentParser(description="Check relative .md links resolve to existing files")
    p.add_argument("root"); a=p.parse_args(); broken=[]; checked=0
    for base,_,files in os.walk(a.root):
        for f in files:
            if not f.endswith(".md"): continue
            path=os.path.join(base,f); text=open(path,encoding="utf-8").read()
            for target in re.findall(r"\]\(([^)]+)\)",text):
                if target.startswith(("http://","https://","#","mailto:")): continue
                checked+=1; dest=os.path.normpath(os.path.join(base,target.split("#")[0]))
                if not os.path.exists(dest): broken.append(f"{path} -> {target}")
    print(f"checked={checked} broken={len(broken)}")
    for b in broken: print("BROKEN: "+b)
    return 1 if broken else 0
if __name__=="__main__": sys.exit(main())
