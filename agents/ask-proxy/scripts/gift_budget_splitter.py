#!/usr/bin/env python3
"""Gift budget splitter: split a gift budget across recipients. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Gift budget splitter: split a gift budget across recipients")
    p.add_argument('--budget',type=float,default=600); p.add_argument('--recipients',default='ana,ben,cid')
    args = p.parse_args()
    names=[x for x in args.recipients.split(',') if x]; print(f'recipients={len(names)} budget={args.budget:.2f} each={args.budget/len(names) if names else 0:.2f}')

if __name__ == "__main__":
    main()
