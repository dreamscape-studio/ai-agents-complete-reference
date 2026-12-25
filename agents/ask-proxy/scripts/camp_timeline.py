#!/usr/bin/env python3
"""Camp timeline: camp planning checkpoints months ahead. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Camp timeline: camp planning checkpoints months ahead")
    p.add_argument('--date',default='2027-07-01',help='camp start YYYY-MM-DD')
    args = p.parse_args()
    d=datetime.date.fromisoformat(args.date); print(f'camp_start={d} shortlist={d-datetime.timedelta(days=90)} register_check={d-datetime.timedelta(days=60)} supplies={d-datetime.timedelta(days=14)}')

if __name__ == "__main__":
    main()
