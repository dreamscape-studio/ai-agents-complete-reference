#!/usr/bin/env python3
"""Lint a delegation prompt for safety elements before sending it to szn."""
import argparse, re, sys
CHECKS={"approval gate":r"approv|ask me before|wait for my",
"ceiling/budget":r"ceiling|budget|maximum|up to",
"evidence of done":r"confirmation|evidence|receipt|reference|source link",
"timezone":r"timezone|utc|gmt|[A-Z][a-z]+/[A-Z][a-z_]+",
"fallback/stop":r"if .*fail|fallback|stop and|instead|do not proceed"}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("text_file",help="file containing the prompt, or - for stdin")
    a=p.parse_args()
    text=sys.stdin.read() if a.text_file=="-" else open(a.text_file,encoding="utf-8").read()
    missing=[k for k,pat in CHECKS.items() if not re.search(pat,text,re.I)]
    for k in CHECKS: print(("MISSING " if k in missing else "present ")+k)
    return 1 if missing else 0
if __name__=="__main__": sys.exit(main())
