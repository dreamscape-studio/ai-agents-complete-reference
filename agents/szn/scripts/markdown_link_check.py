#!/usr/bin/env python3
"""Check relative markdown links under a directory resolve. Local only."""
import argparse, os, re, sys
LINK=re.compile(r"\[[^\]]*\]\(([^)]+)\)")
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("directory")
    a=p.parse_args(); bad=0; checked=0
    for base,_,files in os.walk(a.directory):
        for name in files:
            if not name.endswith(".md"): continue
            path=os.path.join(base,name)
            text=open(path,encoding="utf-8").read()
            for target in LINK.findall(text):
                target=target.split("#")[0].strip()
                if not target or "://" in target or target.startswith("mailto:"): continue
                checked+=1
                if not os.path.exists(os.path.normpath(os.path.join(base,target))):
                    print(f"{path}: broken link {target}"); bad+=1
    print(f"checked: {checked} broken: {bad}")
    return 1 if bad else 0
if __name__=="__main__": sys.exit(main())
