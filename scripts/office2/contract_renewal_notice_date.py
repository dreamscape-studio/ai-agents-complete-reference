#!/usr/bin/env python3
"""Latest notice date to stop an auto-renewing contract

Usage: python3 contract_renewal_notice_date.py [--help] [options]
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
    renewal=datetime.strptime(a.renewal_date,"%Y-%m-%d").date()
    notice=renewal-timedelta(days=a.notice_days)
    return f"renewal: {renewal}\ngive notice by: {notice} ({notice.strftime('%A')})" 


def main():
    p = argparse.ArgumentParser(description='Latest notice date to stop an auto-renewing contract')
    p.add_argument("--renewal-date", type=str, default='2027-03-01', help='Renewal date YYYY-MM-DD')
    p.add_argument("--notice-days", type=int, default=60, help='Notice period days')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
