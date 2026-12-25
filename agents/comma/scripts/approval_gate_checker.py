#!/usr/bin/env python3
"""Decide whether an action may proceed or must pause at needs-review.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse
def main():
    p=argparse.ArgumentParser(description="Apply a simple alone/ask/never approval gate to a proposed action.")
    p.add_argument("--amount",type=float,default=0); p.add_argument("--alone-limit",type=float,default=0)
    p.add_argument("--irreversible",action="store_true"); p.add_argument("--sends-message",action="store_true")
    p.add_argument("--widens-access",action="store_true"); args=p.parse_args()
    reasons=[]
    if args.amount>args.alone_limit: reasons.append(f"amount {args.amount} exceeds alone-limit {args.alone_limit}")
    if args.irreversible: reasons.append("irreversible")
    if args.sends_message: reasons.append("sends in your name")
    if args.widens_access: reasons.append("widens access")
    print("decision=" + ("pause at needs-review: "+"; ".join(reasons) if reasons else "may proceed alone, record evidence"))
if __name__=="__main__": main()
