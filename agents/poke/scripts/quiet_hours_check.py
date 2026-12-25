#!/usr/bin/env python3
"""Check whether a time falls inside a quiet-hours window (may wrap midnight)."""
import argparse
from datetime import time

def parse(s):
    h, m = s.split(":"); return time(int(h), int(m))

def in_window(t, start, end):
    if start <= end: return start <= t < end
    return t >= start or t < end

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--time", required=True, help="time to test, HH:MM")
    p.add_argument("--start", default="22:00", help="quiet start HH:MM")
    p.add_argument("--end", default="07:00", help="quiet end HH:MM")
    a = p.parse_args()
    quiet = in_window(parse(a.time), parse(a.start), parse(a.end))
    print("QUIET" if quiet else "OK-TO-MESSAGE")

if __name__ == "__main__": main()
