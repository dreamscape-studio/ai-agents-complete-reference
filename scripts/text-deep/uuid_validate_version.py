#!/usr/bin/env python3
"""Validate a UUID string and report its version and variant

Usage: python3 uuid_validate_version.py [--help] [options]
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
    import uuid
    try: u=uuid.UUID(a.value)
    except ValueError: return "invalid UUID"
    return f"canonical: {u}\nversion: {u.version}\nvariant: {u.variant}\ninteger: {u.int}" 


def main():
    p = argparse.ArgumentParser(description='Validate a UUID string and report its version and variant')
    p.add_argument("--value", type=str, default='550e8400-e29b-41d4-a716-446655440000', help='UUID')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
