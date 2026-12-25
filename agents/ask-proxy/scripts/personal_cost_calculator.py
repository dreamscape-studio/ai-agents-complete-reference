#!/usr/bin/env python3
"""Personal cost calculator: annual 348 vs monthly 39 break-even. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Personal cost calculator: annual 348 vs monthly 39 break-even")
    p.add_argument('--months',type=int,default=12,help='months of use')
    args = p.parse_args()
    m=args.months; annual=348; monthly=39*m; print(f'months={m} annual_total={annual} monthly_total={monthly} cheaper={"annual" if annual<monthly else "monthly"} breakeven_months={348/39:.2f}')

if __name__ == "__main__":
    main()
