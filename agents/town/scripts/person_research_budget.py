#!/usr/bin/env python3
"""Track capped person-research lookups against a monthly allowance.

Original MIT-licensed helper for the Town reference. Standard library only,
no network, no credentials. It plans/measures locally; it does not call Town.
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta


def main():
    p=argparse.ArgumentParser(description="Check remaining person-research lookups")
    p.add_argument("--cap",type=int,required=True); p.add_argument("--used",type=int,required=True); a=p.parse_args()
    left=a.cap-a.used
    print(f"used {a.used}/{a.cap}; remaining {left}")
    print("spend lookups only where identity is verified and a meeting decision depends on it" if left>0 else "cap reached: use public sources you check yourself or wait for refill")


if __name__ == "__main__":
    main()
