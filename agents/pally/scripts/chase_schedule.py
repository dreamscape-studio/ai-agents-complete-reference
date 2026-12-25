#!/usr/bin/env python3
"""Pally reference helper: Generate chase dates: first chase, one reminder, then stop and escalate.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Generate chase dates: first chase, one reminder, then stop and escalate.")
    p.add_argument('--start',required=True,help='YYYY-MM-DD');p.add_argument('--gap-days',type=int,default=3)
    a = p.parse_args()
    from datetime import date,timedelta;s=date.fromisoformat(a.start);print('chase 1',s);print('chase 2',s+timedelta(days=a.gap_days));print('stop and escalate',s+timedelta(days=2*a.gap_days))


if __name__ == "__main__":
    main()
