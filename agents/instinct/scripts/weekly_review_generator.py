#!/usr/bin/env python3
# Weekly review generator - Generate the weekly accountability review skeleton with ceiling maths.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Generate a weekly Instinct delegation review with ceiling comparison.")
    p.add_argument("--tasks", type=int, default=0, help="Tasks completed this week")
    p.add_argument("--spent", type=float, default=0, help="Delegated spend this month so far")
    p.add_argument("--ceiling", type=float, default=0, help="Monthly ceiling")
    p.add_argument("--open-items", type=int, default=0, help="Items still open")
    p.add_argument("--errors", type=int, default=0, help="Errors or near-misses")
    a = p.parse_args()
    print("## Weekly delegation review")
    print(f"- Tasks completed: {a.tasks}")
    if a.ceiling:
        print(f"- Spend {a.spent:.2f} of ceiling {a.ceiling:.2f} ({a.spent/a.ceiling*100:.0f}%)")
    print(f"- Open items: {a.open_items}")
    print(f"- Errors or near-misses: {a.errors}")
    print("- Messages sent in my name reviewed: [ ]")
    print("- Memory and preferences still accurate: [ ]")
    print("- Unused access revoked: [ ]")
    print("- One rule tightened or loosened on evidence: ")
    print("\nAsk Instinct for its summary, then reconcile spend against your statement.")
    return 0
if __name__ == "__main__": sys.exit(main())
