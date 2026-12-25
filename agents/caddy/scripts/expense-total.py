#!/usr/bin/env python3
"""Sum receipt amounts from lines like '12.50 groceries market'. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,re,sys
from decimal import Decimal
def main():
    p=argparse.ArgumentParser(description="Sum amounts at the start of stdin lines, grouped by category word.")
    p.parse_args(); totals={}
    for line in sys.stdin:
        m=re.match(r"\s*(\d+(?:\.\d{1,2})?)\s+(\S+)",line)
        if m: totals[m.group(2)]=totals.get(m.group(2),Decimal(0))+Decimal(m.group(1))
    for k in sorted(totals): print(k,totals[k])
    print("TOTAL",sum(totals.values(),Decimal(0))); return 0
if __name__=="__main__": raise SystemExit(main())
