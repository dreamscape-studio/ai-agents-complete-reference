#!/usr/bin/env python3
"""Fridge prompt builder: build a fridge-photo dinner prompt from constraints. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Fridge prompt builder: build a fridge-photo dinner prompt from constraints")
    p.add_argument('--servings',type=int,default=4); p.add_argument('--minutes',type=int,default=30); p.add_argument('--avoid',default='nuts')
    args = p.parse_args()
    print(f'Photo attached. Dinner for {args.servings} in {args.minutes} minutes, avoid {args.avoid}. One meal from what is visible, plus missing staples.')

if __name__ == "__main__":
    main()
