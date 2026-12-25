#!/usr/bin/env python3
"""Estimate monthly model cost from usage assumptions you supply.

You provide prices; nothing is fetched and no provider is contacted.
"""
import argparse, sys

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--runs-per-day", type=float, required=True, help="agent runs per day")
    ap.add_argument("--input-tokens", type=float, required=True, help="average input tokens per run")
    ap.add_argument("--output-tokens", type=float, required=True, help="average output tokens per run")
    ap.add_argument("--input-price-per-million", type=float, required=True, help="price per million input tokens")
    ap.add_argument("--output-price-per-million", type=float, required=True, help="price per million output tokens")
    ap.add_argument("--days", type=float, default=30, help="days in the period (default 30)")
    ap.add_argument("--fixed-monthly", type=float, default=0, help="subscription/hosting fixed cost")
    args = ap.parse_args()
    runs = args.runs_per_day * args.days
    input_cost = runs * args.input_tokens / 1_000_000 * args.input_price_per_million
    output_cost = runs * args.output_tokens / 1_000_000 * args.output_price_per_million
    print(f"Runs in period: {runs:.0f}")
    print(f"Input cost:  {input_cost:.2f}")
    print(f"Output cost: {output_cost:.2f}")
    print(f"Fixed cost:  {args.fixed_monthly:.2f}")
    print(f"Total:       {input_cost + output_cost + args.fixed_monthly:.2f}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
