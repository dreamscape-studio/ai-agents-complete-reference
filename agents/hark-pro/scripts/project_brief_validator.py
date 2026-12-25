#!/usr/bin/env python3
"""Validate a Hark Project brief contains goal, budget, approver and close-out.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
FIELDS={"goal":["goal"],"budget":["budget"],"approver":["approv"],"milestones":["milestone","deadline"],"private":["private"],"close-out":["close","done when","criteria"]}
def main():
    p=argparse.ArgumentParser(description="Check a Project brief for required sections")
    p.add_argument("file"); a=p.parse_args(); t=open(a.file,encoding="utf-8").read().lower()
    bad=[k for k,v in FIELDS.items() if not any(x in t for x in v)]
    for k in FIELDS: print(("MISS " if k in bad else "OK   ")+k)
    return 1 if bad else 0
if __name__=="__main__": sys.exit(main())
