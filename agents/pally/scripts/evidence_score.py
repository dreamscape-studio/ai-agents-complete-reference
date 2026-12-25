#!/usr/bin/env python3
"""Pally reference helper: Score evidence of done: confirmation, receipt, source link and calendar match.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Score evidence of done: confirmation, receipt, source link and calendar match.")
    p.add_argument('--confirmation',action='store_true');p.add_argument('--receipt',action='store_true');p.add_argument('--source-link',action='store_true');p.add_argument('--calendar-match',action='store_true')
    a = p.parse_args()
    s=sum([a.confirmation,a.receipt,a.source_link,a.calendar_match]);print(f'evidence={s}/4 {"checked" if s>=3 else "treat as unfinished"}')


if __name__ == "__main__":
    main()
