#!/usr/bin/env python3
"""Check that relative Markdown links resolve to real files."""
import argparse,sys

import os,re
LINK=re.compile(r"\[[^\]]*\]\(([^)]+)\)")
def main():
    p=argparse.ArgumentParser(description="Verify relative Markdown links under a directory.")
    p.add_argument("directory"); a=p.parse_args(); bad=checked=0
    for base,_,files in os.walk(a.directory):
        for fn in files:
            if not fn.endswith(".md"): continue
            path=os.path.join(base,fn); text=open(path,encoding="utf-8").read()
            for target in LINK.findall(text):
                target=target.split()[0].strip("<>")
                if target.startswith(("http://","https://","mailto:","#")): continue
                checked+=1; dest=os.path.normpath(os.path.join(base,target.split("#")[0]))
                if not os.path.exists(dest): print(f"BROKEN {path}: {target}"); bad+=1
    print(f"checked={checked} broken={bad}"); sys.exit(1 if bad else 0)
if __name__=="__main__": main()
