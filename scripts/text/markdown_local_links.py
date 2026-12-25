#!/usr/bin/env python3
# markdown_local_links.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 markdown_local_links.py FILE.md
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, os, re, sys
LINK=re.compile(r"\[[^\]]*\]\(([^)]+)\)")
def main():
    p=argparse.ArgumentParser(description="Check relative Markdown links exist on disk.")
    p.add_argument("file"); a=p.parse_args(); base=os.path.dirname(os.path.abspath(a.file))
    text=open(a.file,encoding="utf-8",errors="replace").read(); bad=0
    for target in LINK.findall(text):
        target=target.strip().split()[0].strip("<>")
        if target.startswith(("http://","https://","mailto:","#")): continue
        path=os.path.normpath(os.path.join(base,target.split("#")[0]))
        status="OK" if os.path.exists(path) else "MISSING"
        if status=="MISSING": bad+=1
        print(f"{status}\t{target}")
    sys.exit(1 if bad else 0)
if __name__=="__main__": main()
