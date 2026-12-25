#!/usr/bin/env python3
"""Check relative Markdown links in a folder resolve to files. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,os,re,sys
def main():
    p=argparse.ArgumentParser(description="Check relative Markdown links under a directory resolve locally.")
    p.add_argument("root"); a=p.parse_args(); bad=0; checked=0
    for dirpath,_,files in os.walk(a.root):
        for f in files:
            if not f.endswith(".md"): continue
            path=os.path.join(dirpath,f); text=open(path,encoding="utf-8").read()
            for target in re.findall(r"\]\(([^)#]+)\)",text):
                if "://" in target or target.startswith("mailto:"): continue
                checked+=1
                if not os.path.exists(os.path.normpath(os.path.join(dirpath,target))):
                    print("BROKEN",path,"->",target); bad+=1
    print(f"checked={checked} broken={bad}"); return 1 if bad else 0
if __name__=="__main__": raise SystemExit(main())
