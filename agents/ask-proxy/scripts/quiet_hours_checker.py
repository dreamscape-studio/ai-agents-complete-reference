#!/usr/bin/env python3
"""Quiet hours checker: check proposed nudge times against quiet hours. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Quiet hours checker: check proposed nudge times against quiet hours")
    p.add_argument('--times',default='09:00,21:30'); p.add_argument('--start',type=int,default=20); p.add_argument('--end',type=int,default=7)
    args = p.parse_args()
    bad=[t for t in args.times.split(',') if t and (int(t.split(':')[0])>=args.start or int(t.split(':')[0])<args.end)]; print(f'quiet_from={args.start}:00 quiet_until={args.end}:00 violations={bad}')

if __name__ == "__main__":
    main()
