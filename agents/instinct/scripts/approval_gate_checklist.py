#!/usr/bin/env python3
# Approval gate checklist generator - Print the right pre-approval checklist for a booking, payment, send, or bill.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
CHECKS = {
 "booking": ["Venue or carrier is exactly the one intended","Date, time, and timezone correct","Party size or passenger names match documents","Total including deposit, bags, and fees shown","Cancellation deadline and fees stated","Confirmation reference will be sent for verification"],
 "payment": ["Merchant or payee identity verified","Amount matches the option approved earlier","Total includes delivery, fees, and taxes","Return or dispute route known","Approval message restates the exact amount","Receipt will be kept outside the chat"],
 "send": ["Exact draft read, not a summary","Names, dates, and amounts checked against sources","Tone matches the relationship","No promise you cannot deliver","Recipient address verified independently","Sent copy will be filed with the thread"],
 "bill": ["Payee and account reference checked (last digits only)","Amount compared with last month","Any jump explained before approval","Billing period and due date correct","Approval tied to the exact amount","Confirmation will be matched to your statement"],
}
def main():
    p = argparse.ArgumentParser(description="Generate an approval-gate checklist for an Instinct errand.")
    p.add_argument("--type", choices=sorted(CHECKS), required=True, help="Kind of approval you are about to give")
    p.add_argument("--amount", default="", help="Exact amount being approved, if money moves")
    a = p.parse_args()
    print("Approval checklist: " + a.type + ((" - amount " + a.amount) if a.amount else ""))
    for item in CHECKS[a.type]: print("[ ] " + item)
    print("\nApprove only when every box is honestly ticked. Instinct checks before purchases; use that pause.")
    return 0
if __name__ == "__main__": sys.exit(main())
