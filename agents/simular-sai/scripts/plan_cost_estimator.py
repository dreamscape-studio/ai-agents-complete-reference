#!/usr/bin/env python3
"""Compare documented Sai plans against measured monthly usage (prices checked 2026-12-25; confirm at checkout).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Compare documented Sai plans against measured monthly usage (prices checked 2026-12-25; confirm at checkout).')
    p.add_argument('--monthly-usd-usage',type=float,required=True); p.add_argument('--workspaces',type=int,default=1)
    a = p.parse_args()
    u=a.monthly_usd_usage; print(f'Measured usage: ${u:.2f}/month across {a.workspaces} workspace(s)')
    print(f'Pay as you go: $50 base incl. $50 usage; estimated total ${max(50,u):.2f} (top-up pricing NOT VERIFIED)')
    print(f'Sai Unlimited: ${500*a.workspaces}/month fair-use, one workspace each')
    print('Explore: $0, daily credits (amount NOT VERIFIED), limited Windows cloud computer')

if __name__ == "__main__":
    main()
