#!/usr/bin/env python3
"""Summarise a week log CSV: date,type,note with type counts.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,csv
from collections import Counter
p=argparse.ArgumentParser(description="Count week-log entries by type")
p.add_argument("csvfile"); a=p.parse_args()
rows=list(csv.DictReader(open(a.csvfile,newline="")))
for k,v in Counter(r["type"] for r in rows).most_common(): print(f"{k}: {v}")
print(f"total: {len(rows)}")
