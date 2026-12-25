#!/usr/bin/env python3
"""Check relative markdown links in a directory tree.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,os,re,sys
LINK=re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")
def main():
    p=argparse.ArgumentParser(description="Verify relative markdown links resolve to existing files.")
    p.add_argument("root"); args=p.parse_args(); bad=0; checked=0
    for dp,_,files in os.walk(args.root):
        for fn in files:
            if not fn.endswith(".md"): continue
            path=os.path.join(dp,fn); text=open(path,encoding="utf-8").read()
            for target in LINK.findall(text):
                if target.startswith(("http://","https://","mailto:")): continue
                checked+=1
                if not os.path.exists(os.path.normpath(os.path.join(dp,target))):
                    print(f"BROKEN {path} -> {target}"); bad+=1
    print(f"checked={checked} broken={bad}")
    return 1 if bad else 0
if __name__=="__main__": sys.exit(main())
