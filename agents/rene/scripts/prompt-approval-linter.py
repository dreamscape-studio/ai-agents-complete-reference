#!/usr/bin/env python3
"""Lint a Rene prompt for approval gate, timezone, and evidence wording.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,sys
p=argparse.ArgumentParser(description="Check a prompt contains approval/evidence/timezone wording")
p.add_argument("file",nargs="?",default="-"); a=p.parse_args()
t=(sys.stdin if a.file=="-" else open(a.file)).read().lower()
checks={"approval gate":any(k in t for k in ("approval","ask me before","wait for my")),
 "evidence":any(k in t for k in ("confirm","evidence","show me")),
 "timezone":any(k in t for k in ("timezone","time zone","utc","gmt")),
 "uncertainty":any(k in t for k in ("unsure","uncertain","flag","guess"))}
for k,v in checks.items(): print(f"{'PASS' if v else 'MISSING'}: {k}")
sys.exit(0 if all(checks.values()) else 1)
