#!/usr/bin/env python3
"""Packing countdown: packing and errand dates before a trip. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Packing countdown: packing and errand dates before a trip")
    p.add_argument('--date',default='2027-03-05',help='trip start YYYY-MM-DD')
    args = p.parse_args()
    d=datetime.date.fromisoformat(args.date); print(f'trip={d} packing_list={d-datetime.timedelta(days=2)} errands={d-datetime.timedelta(days=3)} documents_check={d-datetime.timedelta(days=7)}')

if __name__ == "__main__":
    main()
