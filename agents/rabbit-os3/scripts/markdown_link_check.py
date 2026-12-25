#!/usr/bin/env python3
"""Check relative Markdown links under a directory resolve to files.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, os, re, sys
LINK=re.compile(r"\[[^\]]*\]\(([^)]+)\)")
def main():
    p=argparse.ArgumentParser(description="Check relative Markdown links"); p.add_argument("directory"); a=p.parse_args()
    broken=[]; checked=0
    for root,_,files in os.walk(a.directory):
        for f in files:
            if f.endswith(".md"):
                path=os.path.join(root,f)
                for target in LINK.findall(open(path,encoding="utf-8").read()):
                    target=target.split("#")[0].strip()
                    if not target or "://" in target or target.startswith("mailto:"): continue
                    checked+=1
                    if not os.path.exists(os.path.normpath(os.path.join(root,target))): broken.append(f"{path} -> {target}")
    print(f"{checked} relative links checked, {len(broken)} broken")
    [print(" -",b) for b in broken]
    return 1 if broken else 0
if __name__=="__main__": sys.exit(main())
