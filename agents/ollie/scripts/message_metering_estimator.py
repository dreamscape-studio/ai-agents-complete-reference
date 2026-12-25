#!/usr/bin/env python3
"""Estimate historical Ollie message-metered costs (service closed 2026-11-06).

Historical snapshot checked 2026-12-25: Free $0, 50 messages/month;
Everyday $25, 150/month, top-ups $0.30; Always-On $100, 1000/month,
top-ups $0.25. A message counted as one reply from Ollie; daily
allowances did not accumulate (daily caps are not modelled here).
Use to compare replacement pricing honestly. Stdlib only.
"""
import argparse

TIERS = [
    ("Free (historical)", 0.0, 50, None),
    ("Everyday (historical)", 25.0, 150, 0.30),
    ("Always-On (historical)", 100.0, 1000, 0.25),
]

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--messages", type=int, default=220, help="assistant replies in a month")
    a = p.parse_args(argv)
    if a.messages < 0:
        p.error("messages cannot be negative")
    for name, price, included, topup in TIERS:
        over = max(0, a.messages - included)
        if over and topup is None:
            print(f"{name}: {included} included; {over} over - top-up price NOT VERIFIED for this tier")
        else:
            print(f"{name}: ${price:.2f} + {over} top-up(s) x ${topup or 0:.2f} = ${price + over * (topup or 0):.2f}/month")
    print("\nLesson: metering taxed small useful questions. Carry a usage ceiling into any replacement.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
