#!/usr/bin/env python3
"""Build a bounded Handoff task packet from command-line fields.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
def main():
    p=argparse.ArgumentParser(description="Print a bounded Handoff task packet to paste to Hark")
    p.add_argument("--site",required=True); p.add_argument("--spec",required=True)
    p.add_argument("--stop-point",default="before payment/submit")
    p.add_argument("--account",default="guest",choices=["guest","vault"])
    p.add_argument("--ceiling",type=float)
    a=p.parse_args()
    print(f"Use Handoff at {a.site}. Exact spec: {a.spec}.")
    print(f"Account: {a.account}. Stop {a.stop_point} and wait for my approval.")
    if a.ceiling: print(f"Total ceiling including fees/tax/shipping: {a.ceiling:.2f}.")
    print("Report: line items, grand total, defaults/upsells found, delivery estimate, evidence link.")
    print("Do not create accounts, accept subscriptions, or enter payment details.")
    return 0
if __name__=="__main__": sys.exit(main())
