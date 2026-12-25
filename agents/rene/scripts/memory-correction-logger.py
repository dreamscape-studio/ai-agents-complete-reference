#!/usr/bin/env python3
"""Append a memory correction to a log file with date and confirmation flag.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse
from datetime import date
p=argparse.ArgumentParser(description="Log a memory correction")
p.add_argument("--log",default="memory-corrections.md")
p.add_argument("--wrong",required=True); p.add_argument("--correct",required=True)
p.add_argument("--confirmed",action="store_true",help="Rene confirmed the correction/deletion")
a=p.parse_args()
with open(a.log,"a",encoding="utf-8") as f:
    f.write(f"- {date.today()} | was: {a.wrong} | now: {a.correct} | confirmed: {'yes' if a.confirmed else 'NO - chase repeat-back'}\n")
print(f"logged to {a.log}")
