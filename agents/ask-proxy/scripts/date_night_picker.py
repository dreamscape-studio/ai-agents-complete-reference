#!/usr/bin/env python3
"""Date night picker: deterministic pick from ideas by seed date. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Date night picker: deterministic pick from ideas by seed date")
    p.add_argument('--seed',default='2027-02-14',help='date seed YYYY-MM-DD')
    args = p.parse_args()
    ideas=['cook together','walk and dessert','live music nearby','picnic at sunset','bookshop and coffee','stargazing drive']; d=datetime.date.fromisoformat(args.seed); print(ideas[d.toordinal()%len(ideas)])

if __name__ == "__main__":
    main()
