#!/usr/bin/env python3
"""Split rent fairly by private room size plus shared space share

Usage: python3 rent_split_room_size.py [--help] [options]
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
    people=[(k,float(v)) for k,v in (x.split(":") for x in a.rooms.split(","))]
    total=sum(v for _,v in people)+a.shared_m2; shared_each=a.shared_m2/len(people)
    return "\n".join(f"{name}: {a.rent*(size+shared_each)/total:.2f}" for name,size in people)


def main():
    p = argparse.ArgumentParser(description='Split rent fairly by private room size plus shared space share')
    p.add_argument("--rent", type=float, default=1500.0, help='Monthly rent')
    p.add_argument("--rooms", type=str, default='Ada:14,Grace:10,Alan:8', help='name:room m2 pairs')
    p.add_argument("--shared-m2", type=float, default=30.0, help='Shared space m2')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
