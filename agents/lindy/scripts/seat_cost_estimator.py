#!/usr/bin/env python3
"""Estimate Lindy seat cost from YOUR Billing price. No price is built in: pages conflicted."""
import argparse
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--active-users",type=int,required=True)
    p.add_argument("--price-per-user",type=float,required=True,help="from workspace Billing, not marketing pages")
    p.add_argument("--topups",type=float,default=0.0,help="expected monthly top-up spend")
    p.add_argument("--months",type=int,default=12)
    a=p.parse_args()
    monthly=a.active_users*a.price_per_user+a.topups
    print(f"monthly={monthly:.2f} over {a.months} months={monthly*a.months:.2f}")
    print(f"each extra active user adds {a.price_per_user:.2f}/month")
    return 0
if __name__=="__main__": raise SystemExit(main())
