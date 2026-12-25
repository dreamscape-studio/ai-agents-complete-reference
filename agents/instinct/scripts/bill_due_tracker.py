#!/usr/bin/env python3
# Bill due tracker - Sort upcoming bills by due date and total what needs approval.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
from datetime import date
def main():
    p = argparse.ArgumentParser(description="Track bills awaiting your approval before Instinct pays them.")
    p.add_argument("--bill", action="append", required=True, metavar="NAME:AMOUNT:YYYY-MM-DD",
                   help="Repeat per bill, e.g. --bill electricity:182.50:2026-12-30")
    p.add_argument("--today", default=date.today().isoformat(), help="Reference date YYYY-MM-DD")
    a = p.parse_args()
    today = date.fromisoformat(a.today)
    rows = []
    for raw in a.bill:
        name, amount, due = raw.rsplit(":", 2)
        rows.append((date.fromisoformat(due), name, float(amount)))
    rows.sort()
    total = 0.0
    for due, name, amount in rows:
        days = (due - today).days
        state = "OVERDUE" if days < 0 else ("due today" if days == 0 else f"in {days} day(s)")
        print(f"{due.isoformat()}  {name:<24} {amount:>10.2f}  {state}")
        total += amount
    print(f"\nTotal awaiting approval: {total:.2f} across {len(rows)} bill(s).")
    print("Approve each bill at its exact amount; last month's approval does not carry over.")
    return 0
if __name__ == "__main__": sys.exit(main())
