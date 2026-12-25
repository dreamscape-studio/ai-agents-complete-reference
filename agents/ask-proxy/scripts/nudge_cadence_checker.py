#!/usr/bin/env python3
"""Nudge cadence checker: flag proactive texts above a daily cap from counts. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Nudge cadence checker: flag proactive texts above a daily cap from counts")
    p.add_argument('--counts',default='1,2,4,1'); p.add_argument('--cap',type=int,default=3)
    args = p.parse_args()
    counts=[int(x) for x in args.counts.split(',') if x]; over=[c for c in counts if c>args.cap]; print(f'days={len(counts)} cap={args.cap} days_over_cap={len(over)} max={max(counts) if counts else 0}')

if __name__ == "__main__":
    main()
