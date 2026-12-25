#!/usr/bin/env python3
"""Forecast credit exhaustion from recent daily use.

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Forecast credit exhaustion from recent daily use.')
    p.add_argument('--credits-left',type=float,required=True); p.add_argument('--daily-use',required=True,help='comma-separated recent daily credit use')
    a = p.parse_args()
    import datetime as dt
    use=[float(x) for x in a.daily_use.split(',') if x.strip()]; avg=sum(use)/len(use); days=a.credits_left/avg
    print(f'Average {avg:,.0f} credits/day; {a.credits_left:,.0f} left lasts {days:.1f} days (until {(dt.date.today()+dt.timedelta(days=days)).isoformat()})')

if __name__ == "__main__":
    main()
