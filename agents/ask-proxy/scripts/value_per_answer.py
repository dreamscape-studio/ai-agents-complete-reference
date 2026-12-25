#!/usr/bin/env python3
"""Value per answer: cost per useful answer and per hour saved. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Value per answer: cost per useful answer and per hour saved")
    p.add_argument('--cost',type=float,default=39); p.add_argument('--useful',type=int,default=13); p.add_argument('--hours',type=float,default=2)
    args = p.parse_args()
    print(f'cost={args.cost:.2f} useful_answers={args.useful} cost_per_useful={args.cost/args.useful if args.useful else 0:.2f} hours_saved={args.hours} cost_per_hour_saved={args.cost/args.hours if args.hours else 0:.2f}')

if __name__ == "__main__":
    main()
