#!/usr/bin/env python3
# Confirmation evidence log - Format a booking or payment confirmation for your own records.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Log confirmation evidence outside the chat where you can verify it.")
    p.add_argument("--item", required=True, help="What was booked or paid")
    p.add_argument("--reference", default="", help="Confirmation reference from the provider")
    p.add_argument("--when", default="", help="Date/time of the booking or payment")
    p.add_argument("--terms", default="", help="Cancellation or refund terms")
    a = p.parse_args()
    print("| Item | Reference | When | Terms | Verified |")
    print("|---|---|---|---|---|")
    print(f"| {a.item} | {a.reference or 'MISSING'} | {a.when} | {a.terms} | no |")
    if not a.reference:
        print("\nNo reference: treat this as unconfirmed and ask Instinct for the provider reference.", file=sys.stderr)
        return 2
    print("\nVerify the reference with the provider, then mark Verified yes in your copy.")
    return 0
if __name__ == "__main__": sys.exit(main())
