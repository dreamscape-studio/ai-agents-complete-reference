"""Compare documented Grok Bot tiers (snapshot 2026-12-25; confirm before paying)."""
import argparse, sys
TIERS={"premium":(30,300),"super":(100,1000),"ultra":(200,2000)}
def main():
    p=argparse.ArgumentParser(description="Compare Premium/Super/Ultra cost. Free and Plus do not include Grok Bot. Tax excluded.")
    p.add_argument("--months",type=int,default=12,help="months of use to cost (default 12)")
    p.add_argument("--topups-per-month",type=float,default=0.0,help="your average monthly top-up spend on current tier")
    p.add_argument("--current",choices=sorted(TIERS),default="premium",help="current tier")
    a=p.parse_args()
    for name,(monthly,annual) in TIERS.items():
        by_month=monthly*a.months
        years,rem=divmod(a.months,12)
        by_annual=annual*years+monthly*rem
        extra=a.topups_per_month*a.months if name==a.current else 0
        print(f"{name:8s} monthly-plan ${by_month:,.0f}  annual-plan mix ${by_annual:,.0f}  plus top-ups ${extra:,.0f}  best ${min(by_month,by_annual)+extra:,.0f}")
    print("Snapshot 2026-12-25 from official pricing docs; confirm current prices before paying.")
    return 0
if __name__=="__main__": sys.exit(main())
