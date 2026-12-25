#!/usr/bin/env python3
"""Check an evidence pack text contains confirmation, total, terms and link.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,re,sys
CHECKS={"confirmation":r"confirm|reference|booking code","total":r"total|amount|price","terms":r"cancel|refund|terms","link":r"https?://"}
def main():
    p=argparse.ArgumentParser(description="Verify an evidence pack mentions confirmation, total, terms and a source link.")
    p.add_argument("file"); args=p.parse_args(); text=open(args.file,encoding="utf-8").read().lower(); miss=[]
    for k,pat in CHECKS.items():
        ok=bool(re.search(pat,text)); print(f"{'OK ' if ok else 'MISS'} {k}")
        if not ok: miss.append(k)
    print("verdict="+("complete" if not miss else "incomplete: "+", ".join(miss)))
    return 0 if not miss else 1
if __name__=="__main__": sys.exit(main())
