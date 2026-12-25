#!/usr/bin/env python3
"""Reminder lead calculator: reminder date from event date and lead days. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Reminder lead calculator: reminder date from event date and lead days")
    p.add_argument('--date',default='2027-06-14'); p.add_argument('--lead',type=int,default=21)
    args = p.parse_args()
    d=datetime.date.fromisoformat(args.date); print(f'event={d} lead_days={args.lead} remind_on={d-datetime.timedelta(days=args.lead)}')

if __name__ == "__main__":
    main()
