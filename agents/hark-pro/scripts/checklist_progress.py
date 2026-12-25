#!/usr/bin/env python3
"""Report completion of a markdown checklist file.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
def main():
    p=argparse.ArgumentParser(description="Count checked/unchecked boxes in a markdown checklist")
    p.add_argument("file"); a=p.parse_args(); done=todo=[]
    done=[]; todo=[]
    for line in open(a.file,encoding="utf-8"):
        s=line.strip()
        if s.startswith("- [x]") or s.startswith("- [X]"): done.append(s[5:].strip())
        elif s.startswith("- [ ]"): todo.append(s[5:].strip())
    total=len(done)+len(todo)
    print(f"{len(done)}/{total} done ({(100*len(done)/total if total else 0):.0f}%)")
    for t in todo: print("TODO: "+t)
    return 0
if __name__=="__main__": sys.exit(main())
