#!/usr/bin/env python3
"""Birthday lead planner: gift/order/reminder dates before a birthday. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Birthday lead planner: gift/order/reminder dates before a birthday")
    p.add_argument('--date',default='2027-06-14',help='birthday YYYY-MM-DD')
    args = p.parse_args()
    d=datetime.date.fromisoformat(args.date); print(f'birthday={d} gift_idea_nudge={d-datetime.timedelta(days=7)} last_order_check={d-datetime.timedelta(days=4)} card_ready={d-datetime.timedelta(days=1)}')

if __name__ == "__main__":
    main()
