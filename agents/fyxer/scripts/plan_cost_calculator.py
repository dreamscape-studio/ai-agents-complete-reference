#!/usr/bin/env python3
"""Compare Fyxer Free, Pro, and Team cost for a seat count, monthly versus annual billing.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--seats',type=int,default=1)
    a = parser.parse_args()
    for name,mo,yr in [('Free',0,0),('Pro',49,37),('Team',99,64)]:print(f'{name}: monthly ${mo*a.seats}/mo, annual-billed ${yr*a.seats}/mo (${yr*a.seats*12}/yr) for {a.seats} seat(s); Viewers free')

if __name__ == "__main__":
    main()
