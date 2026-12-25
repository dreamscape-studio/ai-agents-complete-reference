#!/usr/bin/env python3
"""Validate connection register CSV: service,scope,purpose,revoke,connected_on.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,csv,sys
p=argparse.ArgumentParser(description="Check every connection has scope, purpose, revocation path")
p.add_argument("csvfile"); a=p.parse_args(); bad=0
for r in csv.DictReader(open(a.csvfile,newline="")):
    for f in ("service","scope","purpose","revoke","connected_on"):
        if not (r.get(f) or "").strip(): print(f"{r.get('service','?')}: missing {f}"); bad+=1
print("OK" if bad==0 else f"{bad} issue(s)"); sys.exit(1 if bad else 0)
