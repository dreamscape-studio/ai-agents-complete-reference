#!/usr/bin/env python3
"""Trial text tracker: score first 30 free texts from a CSV of usefulness ratings. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Trial text tracker: score first 30 free texts from a CSV of usefulness ratings")
    p.add_argument('--ratings',default='5,4,3',help='comma usefulness ratings 1-5')
    args = p.parse_args()
    rows=[float(x) for x in args.ratings.split(',') if x]; print(f'texts={len(rows)} of_first_30_remaining={max(0,30-len(rows))} mean_usefulness={(sum(rows)/len(rows) if rows else 0):.2f}')

if __name__ == "__main__":
    main()
