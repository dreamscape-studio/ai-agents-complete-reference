#!/usr/bin/env python3
"""Pally reference helper: Hours of your time the $95/month Cloud Mac must save each month to break even at your hourly value.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Hours of your time the $95/month Cloud Mac must save each month to break even at your hourly value.")
    p.add_argument('--hourly-value',type=float,required=True);p.add_argument('--monthly-cost',type=float,default=95)
    a = p.parse_args()
    print(f'break-even hours per month={a.monthly_cost/a.hourly_value:.2f}') if a.hourly_value>0 else print('hourly value must be positive')


if __name__ == "__main__":
    main()
