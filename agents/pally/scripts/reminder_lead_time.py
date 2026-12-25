#!/usr/bin/env python3
"""Pally reference helper: Latest moment to send a reminder given an event time and preparation minutes needed.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Latest moment to send a reminder given an event time and preparation minutes needed.")
    p.add_argument('--event',required=True,help='ISO datetime');p.add_argument('--prep-minutes',type=int,required=True)
    a = p.parse_args()
    from datetime import datetime,timedelta;e=datetime.fromisoformat(a.event);print('remind by',(e-timedelta(minutes=a.prep_minutes)).isoformat())


if __name__ == "__main__":
    main()
