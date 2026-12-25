#!/usr/bin/env python3
# Monthly ceiling tracker - Track delegated spending against your monthly ceiling.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Track delegated spending against a monthly ceiling.")
    p.add_argument("--ceiling", type=float, required=True, help="Monthly ceiling amount")
    p.add_argument("--spent", action="append", type=float, default=[], metavar="AMOUNT",
                   help="Repeat per delegated purchase, bill, or fee this month")
    p.add_argument("--alert-percent", type=float, default=75, help="Warn at this percent of ceiling")
    a = p.parse_args()
    total = sum(a.spent)
    pct = (total / a.ceiling * 100) if a.ceiling else 0
    print(f"Spent {total:.2f} of ceiling {a.ceiling:.2f} ({pct:.0f}%). Remaining {a.ceiling-total:.2f}.")
    if total > a.ceiling: print("CEILING BREACHED: pause delegated spending per your pause rule.")
    elif pct >= a.alert_percent: print(f"Alert: past {a.alert_percent:g}% of ceiling; approve the rest of the month carefully.")
    else: print("Inside ceiling.")
    print("Count purchases, bills, and fees. Instinct is currently $0, but your money still moves.")
    return 0
if __name__ == "__main__": sys.exit(main())
