#!/usr/bin/env python3
"""Show days since a follow-up was sent and whether it is overdue. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse
from datetime import date
def main():
    p=argparse.ArgumentParser(description="Compute follow-up age in days against an overdue threshold.")
    p.add_argument("sent",help="sent date YYYY-MM-DD"); p.add_argument("--threshold",type=int,default=5)
    p.add_argument("--today",default=None); a=p.parse_args()
    sent=date.fromisoformat(a.sent); today=date.fromisoformat(a.today) if a.today else date.today()
    age=(today-sent).days; print(f"age_days={age} overdue={age>=a.threshold}"); return 0
if __name__=="__main__": raise SystemExit(main())
