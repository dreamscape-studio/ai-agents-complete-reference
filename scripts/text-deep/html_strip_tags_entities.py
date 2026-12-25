#!/usr/bin/env python3
"""Strip HTML tags and decode entities to plain text

Usage: python3 html_strip_tags_entities.py [--help] [options]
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
    import html as htmlmod
    text=re.sub(r"<[^>]+>"," ",a.html); text=htmlmod.unescape(text)
    return re.sub(r"\s+"," ",text).strip()


def main():
    p = argparse.ArgumentParser(description='Strip HTML tags and decode entities to plain text')
    p.add_argument("--html", type=str, default='<p>Hello &amp; <b>welcome</b> &#8212; friend</p>', help='HTML snippet')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
