#!/usr/bin/env python3
"""Mental load scorer: score anticipating/remembering/planning load by owner. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Mental load scorer: score anticipating/remembering/planning load by owner")
    p.add_argument('--scores',default='partner_a=12,partner_b=5',help='owner=count pairs')
    args = p.parse_args()
    parts=dict(p.split('=') for p in args.scores.split(',')); total=sum(int(v) for v in parts.values()); print(f'owners={parts} total={total} top={max(parts,key=lambda k:int(parts[k])) if parts else None}')

if __name__ == "__main__":
    main()
