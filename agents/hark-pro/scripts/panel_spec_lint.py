#!/usr/bin/env python3
"""Lint a Panel spec file for honesty fields (source, freshness, stale state).

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
REQUIRED=["source","headline","refresh","stale","empty","never","verified"]
def main():
    p=argparse.ArgumentParser(description="Check a Panel spec markdown file for required fields")
    p.add_argument("file"); a=p.parse_args(); text=open(a.file,encoding="utf-8").read().lower()
    missing=[r for r in REQUIRED if r not in text]
    for r in REQUIRED: print(("OK   " if r not in missing else "MISS ")+r)
    print("Panel spec complete" if not missing else f"Missing: {', '.join(missing)}")
    return 1 if missing else 0
if __name__=="__main__": sys.exit(main())
