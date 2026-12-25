#!/usr/bin/env python3
"""Lint a commit message subject for length, mood and trailing period

Usage: python3 commit_message_lint.py [--help] [options]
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
    msg=a.message.strip(); issues=[]
    if len(msg)>50: issues.append(f"subject {len(msg)} chars (>50)")
    if msg.endswith("."): issues.append("trailing period")
    if msg and not msg[0].isupper(): issues.append("not capitalised")
    if re.match(r"(?i)(added|adds|adding|fixed|fixes|changed)\b",msg): issues.append("prefer imperative mood")
    return f"subject: {msg}\nlength: {len(msg)}\nissues: {issues or 'none'}" 


def main():
    p = argparse.ArgumentParser(description='Lint a commit message subject for length, mood and trailing period')
    p.add_argument("--message", type=str, default='Add offline export for reports', help='Commit subject')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
