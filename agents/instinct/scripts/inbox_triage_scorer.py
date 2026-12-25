#!/usr/bin/env python3
# Inbox triage scorer - Rank inbox decision items by deadline and importance.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Rank inbox items needing your decision, mirroring an Instinct triage brief.")
    p.add_argument("--message", action="append", required=True, metavar="SENDER:DAYS_LEFT:IMPORTANCE",
                   help="Repeat per message; importance 1-5, days_left until its deadline")
    a = p.parse_args()
    rows = []
    for raw in a.message:
        sender, days, imp = raw.rsplit(":", 2)
        days, imp = int(days), int(imp)
        urgency = 5 if days <= 0 else max(1, 6 - days)
        rows.append((imp * 2 + urgency, sender, days, imp))
    for score, sender, days, imp in sorted(rows, reverse=True):
        print(f"score {score:>2}  {sender:<28} deadline in {days} day(s), importance {imp}/5")
    print("\nDecide from the top. Drafts are prepared by the agent; sending waits for your approval.")
    return 0
if __name__ == "__main__": sys.exit(main())
