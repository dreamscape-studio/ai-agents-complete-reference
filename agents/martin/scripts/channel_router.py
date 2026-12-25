#!/usr/bin/env python3
"""Recommend a channel for a matter by rules.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


def main():
    p = argparse.ArgumentParser(description="Recommend how to reach Martin: --urgent --documents --sensitive --work flags.")
    p.add_argument("--urgent", action="store_true"); p.add_argument("--documents", action="store_true")
    p.add_argument("--sensitive", action="store_true"); p.add_argument("--work", action="store_true")
    p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    if a.demo: a.urgent = True
    if a.sensitive: print("Most private channel you control; never a shared chat. Approval gate explicit.")
    elif a.urgent: print("Call or text Martin now; follow up in writing with names, times and numbers.")
    elif a.documents: print("Email, with the thread or files attached and constraints in the message.")
    elif a.work: print("Slack DM or mention, inside workspace boundaries you set.")
    else: print("Quick capture by WhatsApp, SMS or app; require echo-back of the to-do created.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
