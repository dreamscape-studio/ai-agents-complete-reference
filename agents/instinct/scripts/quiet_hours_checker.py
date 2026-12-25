#!/usr/bin/env python3
# Quiet hours checker - Check whether a time falls inside your quiet hours, overnight included.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def mins(t):
    h, m = t.split(":"); return int(h) * 60 + int(m)
def main():
    p = argparse.ArgumentParser(description="Check a time against quiet hours for batched Instinct reports.")
    p.add_argument("--start", required=True, help="Quiet hours start HH:MM")
    p.add_argument("--end", required=True, help="Quiet hours end HH:MM")
    p.add_argument("--time", required=True, help="Time to check HH:MM")
    a = p.parse_args()
    s, e, t = mins(a.start), mins(a.end), mins(a.time)
    inside = (s <= t < e) if s < e else (t >= s or t < e)
    print(f"{a.time} is {'INSIDE' if inside else 'outside'} quiet hours {a.start}-{a.end}.")
    print("Inside means batch non-urgent reports; only your defined urgent exceptions break through.")
    return 0
if __name__ == "__main__": sys.exit(main())
