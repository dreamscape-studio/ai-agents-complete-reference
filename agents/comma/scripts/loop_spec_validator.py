#!/usr/bin/env python3
"""Validate a Loop specification text file.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,sys
REQUIRED={"trigger":"what event fires the Loop","quiet":"when it must stay silent","stop":"when it ends","ceiling":"credit/money ceiling","escalate":"what may break quiet hours"}
def main():
    p=argparse.ArgumentParser(description="Check a Loop spec file mentions trigger, quiet rule, stop condition, ceiling and escalation.")
    p.add_argument("spec_file"); args=p.parse_args()
    text=open(args.spec_file,encoding="utf-8").read().lower(); missing=[]
    for k,why in REQUIRED.items():
        print(f"{'OK ' if k in text else 'MISS'} {k}: {why}")
        if k not in text: missing.append(k)
    print("verdict=" + ("ready" if not missing else "incomplete: "+", ".join(missing)))
    return 0 if not missing else 1
if __name__=="__main__": sys.exit(main())
