#!/usr/bin/env python3
"""Pally reference helper: Total cost of a booking including nightly rate, fees and tax, so an approval quotes the charged total.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Total cost of a booking including nightly rate, fees and tax, so an approval quotes the charged total.")
    p.add_argument('--nightly',type=float,required=True);p.add_argument('--nights',type=int,required=True);p.add_argument('--fees',type=float,default=0);p.add_argument('--tax-rate',type=float,default=0,help='e.g. 0.12')
    a = p.parse_args()
    sub=a.nightly*a.nights+a.fees;print(f'subtotal={sub:.2f} tax={sub*a.tax_rate:.2f} total={sub*(1+a.tax_rate):.2f}')


if __name__ == "__main__":
    main()
