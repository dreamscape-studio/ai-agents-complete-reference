#!/usr/bin/env python3
"""Deduplicate digest lines by normalised subject.

Original utility for the Martin reference (MIT). Local files only; no network,
no credentials, no sending. It supports the human side of delegating inbox,
calendar, follow-up and briefing work to Martin; it does not talk to Martin.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta


import re
def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower()).strip()
def main():
    p = argparse.ArgumentParser(description="Deduplicate subject lines from a text file, one per line, ignoring Re:/Fwd: and punctuation.")
    p.add_argument("text_file", nargs="?"); p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    lines = (["Re: Quote approval", "Quote approval!", "Fwd: Workshop date", "Workshop date"]
             if a.demo else [l.rstrip("\n") for l in open(a.text_file, encoding="utf-8")] if a.text_file else p.error("give a text file or --demo"))
    seen = {}
    for line in lines:
        key = norm(re.sub(r"^(re|fwd):\s*", "", line, flags=re.I))
        seen.setdefault(key, []).append(line)
    for key, group in seen.items():
        print(f"{group[0]}" + (f"  (+{len(group)-1} duplicate(s))" if len(group) > 1 else ""))
    print(f"{len(lines)} lines -> {len(seen)} unique subjects")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
