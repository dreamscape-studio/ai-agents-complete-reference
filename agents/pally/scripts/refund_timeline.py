#!/usr/bin/env python3
"""Pally reference helper: Days since a refund was promised, and days left before an escalation deadline you set.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Days since a refund was promised, and days left before an escalation deadline you set.")
    p.add_argument('--promised',required=True,help='YYYY-MM-DD');p.add_argument('--escalate-by',required=True,help='YYYY-MM-DD');p.add_argument('--today',default=None,help='YYYY-MM-DD, default today')
    a = p.parse_args()
    from datetime import date;t=date.fromisoformat(a.today) if a.today else date.today();print(f'days since promise={(t-date.fromisoformat(a.promised)).days} days to escalation={(date.fromisoformat(a.escalate_by)-t).days}')


if __name__ == "__main__":
    main()
