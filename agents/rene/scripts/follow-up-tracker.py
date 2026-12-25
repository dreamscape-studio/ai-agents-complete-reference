#!/usr/bin/env python3
"""List overdue follow-ups from CSV: person,topic,promised(YYYY-MM-DD),chases.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse,csv,sys
from datetime import date
p=argparse.ArgumentParser(description="Overdue follow-ups from CSV")
p.add_argument("csvfile"); p.add_argument("--max-chases",type=int,default=2)
p.add_argument("--today",default=date.today().isoformat())
a=p.parse_args(); today=date.fromisoformat(a.today)
for r in csv.DictReader(open(a.csvfile,newline="")):
    due=date.fromisoformat(r["promised"]); ch=int(r.get("chases") or 0)
    if due<today:
        action="STOP: chase limit reached" if ch>=a.max_chases else "draft next chase for approval"
        print(f"{r['person']}: {r['topic']} promised {due} ({(today-due).days}d ago, chases={ch}) -> {action}")
