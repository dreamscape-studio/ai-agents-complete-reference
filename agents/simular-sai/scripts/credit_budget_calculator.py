#!/usr/bin/env python3
"""Convert Sai credits to USD and estimate days of use (50,000 credits = $50 on Pay as you go, checked 2026-12-25).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Convert Sai credits to USD and estimate days of use (50,000 credits = $50 on Pay as you go, checked 2026-12-25).')
    p.add_argument('--credits',type=float,required=True); p.add_argument('--daily-use',type=float,default=0)
    a = p.parse_args()
    usd=a.credits*0.001; print(f'{a.credits:,.0f} credits = ${usd:,.2f} of usage')
    if a.daily_use>0: print(f'At {a.daily_use:,.0f} credits/day: {a.credits/a.daily_use:.1f} days')

if __name__ == "__main__":
    main()
