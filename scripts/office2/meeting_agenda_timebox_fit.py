#!/usr/bin/env python3
"""Check whether agenda items fit a meeting length with buffer

Usage: python3 meeting_agenda_timebox_fit.py [--help] [options]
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
    items=[(k,int(v)) for k,v in (x.split(":") for x in a.items.split(","))]
    total=sum(v for _,v in items); buffer=a.meeting_minutes-total
    rows=[f"{k}: {v} min" for k,v in items]
    return "\n".join(rows)+f"\nplanned: {total} min\nbuffer: {buffer} min\nfits: {buffer>=0}" 


def main():
    p = argparse.ArgumentParser(description='Check whether agenda items fit a meeting length with buffer')
    p.add_argument("--items", type=str, default='Intro:5,Review:20,Decisions:15,Actions:10', help='name:minutes pairs')
    p.add_argument("--meeting-minutes", type=int, default=60, help='Meeting length minutes')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
