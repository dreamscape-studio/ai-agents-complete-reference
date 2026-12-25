#!/usr/bin/env python3
"""Reconcile a Handoff checkout rehearsal total against line items.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,sys
def main():
    p=argparse.ArgumentParser(description="Sum cart lines and compare with quoted grand total")
    p.add_argument("--item",action="append",default=[],help="name:price (repeatable)")
    p.add_argument("--shipping",type=float,default=0); p.add_argument("--tax",type=float,default=0)
    p.add_argument("--fees",type=float,default=0); p.add_argument("--quoted-total",type=float)
    p.add_argument("--ceiling",type=float)
    a=p.parse_args(); subtotal=0.0
    for it in a.item:
        name,_,price=it.rpartition(":"); subtotal+=float(price); print(f"{name}: {float(price):.2f}")
    total=subtotal+a.shipping+a.tax+a.fees
    print(f"subtotal={subtotal:.2f} shipping={a.shipping:.2f} tax={a.tax:.2f} fees={a.fees:.2f} total={total:.2f}")
    if a.quoted_total is not None:
        print("MATCH" if abs(total-a.quoted_total)<0.01 else f"MISMATCH quoted={a.quoted_total:.2f} diff={a.quoted_total-total:+.2f}")
    if a.ceiling is not None: print("WITHIN CEILING" if total<=a.ceiling else "OVER CEILING - do not approve")
    return 0
if __name__=="__main__": sys.exit(main())
