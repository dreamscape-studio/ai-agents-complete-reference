#!/usr/bin/env python3
"""Forecast month-end credit use from credits used so far and day of month.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--used',type=float,required=True);parser.add_argument('--day',type=int,required=True);parser.add_argument('--allowance',type=float,default=3000)
    a = parser.parse_args()
    forecast=a.used/a.day*30;print(f'forecast {forecast:.0f} of {a.allowance:.0f} credits ({forecast/a.allowance*100:.0f}%)')

if __name__ == "__main__":
    main()
