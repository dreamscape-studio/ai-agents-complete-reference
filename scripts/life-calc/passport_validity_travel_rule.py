#!/usr/bin/env python3
"""Check passport validity against a six-month travel rule

Usage: python3 passport_validity_travel_rule.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    from datetime import datetime
    expiry=datetime.strptime(a.expiry,"%Y-%m-%d").date()
    ret=datetime.strptime(a.return_date,"%Y-%m-%d").date()
    required=ret+timedelta(days=a.months_required*30)
    return f"expiry: {expiry}\nvalidity needed until approx: {required}\nmeets rule: {expiry>=required}\nmargin days: {(expiry-required).days}" 


def main():
    p = argparse.ArgumentParser(description='Check passport validity against a six-month travel rule')
    p.add_argument("--expiry", type=str, default='2027-08-15', help='Passport expiry YYYY-MM-DD')
    p.add_argument("--return-date", type=str, default='2027-02-20', help='Return date YYYY-MM-DD')
    p.add_argument("--months-required", type=int, default=6, help='Months validity required after return')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
