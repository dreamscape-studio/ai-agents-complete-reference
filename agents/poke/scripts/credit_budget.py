#!/usr/bin/env python3
"""Project Ultra credit burn to month end and flag reserve breaches."""
import argparse

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--balance", type=float, required=True, help="credits remaining")
    p.add_argument("--daily-burn", type=float, required=True, help="average credits/day")
    p.add_argument("--days-left", type=int, required=True)
    p.add_argument("--reserve", type=float, default=0, help="credits to keep in reserve")
    a = p.parse_args()
    projected = a.balance - a.daily_burn * a.days_left
    print(f"projected month-end balance: {projected:.2f}")
    print("RESERVE BREACH" if projected < a.reserve else "within reserve")
    if a.daily_burn > 0:
        print(f"days until empty at current burn: {a.balance / a.daily_burn:.1f}")

if __name__ == "__main__": main()
