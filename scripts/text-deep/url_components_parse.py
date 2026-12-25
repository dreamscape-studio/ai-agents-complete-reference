#!/usr/bin/env python3
"""Split a URL into scheme, host, path, query and fragment

Usage: python3 url_components_parse.py [--help] [options]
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
    from urllib.parse import urlparse,parse_qs
    u=urlparse(a.url)
    return (f"scheme: {u.scheme}\nhost: {u.hostname}\nport: {u.port}\npath: {u.path}\n"
            f"query: {parse_qs(u.query)}\nfragment: {u.fragment}")


def main():
    p = argparse.ArgumentParser(description='Split a URL into scheme, host, path, query and fragment')
    p.add_argument("--url", type=str, default='https://example.com:8080/docs/page?q=offline&lang=en#top', help='URL')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
