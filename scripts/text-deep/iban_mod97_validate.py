#!/usr/bin/env python3
"""IBAN structure and mod-97 checksum validation

Usage: python3 iban_mod97_validate.py [--help] [options]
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
    s2=re.sub(r"\s","",a.iban).upper(); rearr=s2[4:]+s2[:4]
    num="".join(str(int(c,36)) for c in rearr)
    return f"country: {s2[:2]} check digits: {s2[2:4]}\nlength: {len(s2)}\nmod97: {int(num)%97}\nvalid: {int(num)%97==1}" 


def main():
    p = argparse.ArgumentParser(description='IBAN structure and mod-97 checksum validation')
    p.add_argument("--iban", type=str, default='GB29 NWBK 6016 1331 9268 19', help='IBAN')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
