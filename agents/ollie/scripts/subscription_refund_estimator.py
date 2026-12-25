#!/usr/bin/env python3
"""Estimate a prorated subscription refund after a service shutdown (Ollie: 2026-11-06).

Ollie's farewell notice said billing would be cancelled with refunds for
partial or unused months (historical; checked 2026-12-25). This estimates
the unused-portion amount from your own invoice figures so you can match
it against a statement. It does not prove what any maker owes. Stdlib.
"""
import argparse

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--monthly-price", type=float, default=25.0, help="price paid for the period (default 25, the historical Everyday tier)")
    p.add_argument("--period-days", type=int, default=30, help="days in the paid period")
    p.add_argument("--unused-days", type=int, default=12, help="unused days after shutdown/cancellation")
    p.add_argument("--prepaid-months", type=float, default=0.0, help="whole prepaid unused months beyond this period")
    a = p.parse_args(argv)
    if a.period_days <= 0 or not (0 <= a.unused_days <= a.period_days):
        p.error("unused-days must be within period-days, and period-days positive")
    partial = a.monthly_price * a.unused_days / a.period_days
    whole = a.monthly_price * a.prepaid_months
    print(f"Partial-period estimate: {a.monthly_price:.2f} x {a.unused_days}/{a.period_days} = {partial:.2f}")
    if whole:
        print(f"Prepaid whole months:    {whole:.2f}")
    print(f"Total to look for:       {partial + whole:.2f}")
    print("Match against card/bank statements; if absent, enquire with invoice dates and amounts.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
