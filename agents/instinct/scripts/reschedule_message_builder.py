#!/usr/bin/env python3
# Reschedule message builder - Draft a secure-first reschedule request for an appointment or reservation.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Draft an Instinct reschedule request with windows and secure-first ordering.")
    p.add_argument("--provider", required=True, help="Dentist, venue, meeting, etc.")
    p.add_argument("--current", required=True, help="Current date/time, with timezone if relevant")
    p.add_argument("--windows", required=True, help="Acceptable new windows, e.g. 'Thursday or Friday morning'")
    p.add_argument("--fee-tolerance", default="tell me any fee before agreeing to it", help="Late-change fee rule")
    a = p.parse_args()
    print(f"Move my {a.provider} appointment from {a.current} to any of these windows: {a.windows}.")
    print("Secure the new time before releasing the old one.")
    print(f"Fee rule: {a.fee_tolerance}.")
    print("Confirm the new time in writing and update my calendar and reminder.")
    return 0
if __name__ == "__main__": sys.exit(main())
