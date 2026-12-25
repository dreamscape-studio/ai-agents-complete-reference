#!/usr/bin/env python3
"""Yearly cost of subscriptions and savings from cancelling some

Usage: python3 subscription_audit_yearly_cost.py [--help] [options]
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
    subs=[(k,float(v)) for k,v in (x.split(":") for x in a.subs.split(","))]
    cancel={x.strip() for x in a.cancel.split(",") if x.strip()}
    monthly=sum(v for _,v in subs); saved=sum(v for k,v in subs if k in cancel)
    return f"monthly total: {monthly:.2f} yearly: {monthly*12:.2f}\ncancelling {sorted(cancel)} saves yearly: {saved*12:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Yearly cost of subscriptions and savings from cancelling some')
    p.add_argument("--subs", type=str, default='Music:10.99,Video:15.49,Cloud:2.99,GymApp:7.99', help='name:monthly price pairs')
    p.add_argument("--cancel", type=str, default='GymApp', help='Comma-separated names to cancel')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
