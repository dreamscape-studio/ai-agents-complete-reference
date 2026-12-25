#!/usr/bin/env python3
"""Pally reference helper: Days until a subscription renewal and the last safe cancellation date given a notice period.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Days until a subscription renewal and the last safe cancellation date given a notice period.")
    p.add_argument('--renewal',required=True,help='YYYY-MM-DD');p.add_argument('--notice-days',type=int,default=0);p.add_argument('--today',default=None)
    a = p.parse_args()
    from datetime import date,timedelta;t=date.fromisoformat(a.today) if a.today else date.today();r=date.fromisoformat(a.renewal);print(f'days to renewal={(r-t).days} cancel by={r-timedelta(days=a.notice_days)}')


if __name__ == "__main__":
    main()
