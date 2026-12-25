#!/usr/bin/env python3
"""Score an exit-readiness checklist file by checked items.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, re, sys
def main():
    p=argparse.ArgumentParser(description="Score exit readiness from a Markdown checklist"); p.add_argument("file"); a=p.parse_args()
    t=open(a.file,encoding="utf-8").read(); done=len(re.findall(r"- \[x\]",t,re.I)); total=len(re.findall(r"- \[[ x]\]",t,re.I))
    print(f"{done}/{total} exit items checked")
    return 0 if total and done==total else 1
if __name__=="__main__": sys.exit(main())
