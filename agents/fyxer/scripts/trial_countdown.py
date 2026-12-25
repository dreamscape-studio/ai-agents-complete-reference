#!/usr/bin/env python3
"""Show days left in a 7-day Fyxer Team trial from a start date.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('start',help='trial start date YYYY-MM-DD')
    a = parser.parse_args()
    import datetime;start=datetime.date.fromisoformat(a.start);end=start+datetime.timedelta(days=7);print(f'trial ends {end.isoformat()}; decide seats and plan before then')

if __name__ == "__main__":
    main()
