#!/usr/bin/env python3
"""Pally reference helper: Check whether a HH:MM time falls inside quiet hours that may wrap past midnight.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Check whether a HH:MM time falls inside quiet hours that may wrap past midnight.")
    p.add_argument('--time',required=True);p.add_argument('--start',required=True);p.add_argument('--end',required=True)
    a = p.parse_args()
    m=lambda s:int(s[:2])*60+int(s[3:]);t,s,e=m(a.time),m(a.start),m(a.end);inside=(s<=t<e) if s<e else (t>=s or t<e);print('quiet' if inside else 'not quiet')


if __name__ == "__main__":
    main()
