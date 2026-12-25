#!/usr/bin/env python3
"""Value a negotiated offer over its full term.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse
def main():
    p = argparse.ArgumentParser(description="Compare current versus offered price over the term, with credits and fees.")
    p.add_argument("--current-monthly", type=float, required=True); p.add_argument("--offered-monthly", type=float, required=True)
    p.add_argument("--months", type=int, required=True); p.add_argument("--one-off-fee", type=float, default=0.0)
    p.add_argument("--credit", type=float, default=0.0); p.add_argument("--teaser-months", type=int, default=0,
                   help="months at offered price before it rises to --after-teaser-monthly")
    p.add_argument("--after-teaser-monthly", type=float, default=None)
    args = p.parse_args()
    stay = args.current_monthly * args.months
    if args.teaser_months and args.after_teaser_monthly is not None:
        offer = args.offered_monthly * args.teaser_months + args.after_teaser_monthly * (args.months - args.teaser_months)
    else:
        offer = args.offered_monthly * args.months
    offer += args.one_off_fee - args.credit
    print(f"stay_total={stay:.2f} offer_total={offer:.2f} saving={stay-offer:.2f} verdict={'accept' if offer < stay else 'decline'}")
if __name__ == "__main__": main()
