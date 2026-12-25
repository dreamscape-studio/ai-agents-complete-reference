#!/usr/bin/env python3
# Refund deadline calculator - Work out when a promised refund becomes a chase or a dispute.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
from datetime import date, timedelta
def main():
    p = argparse.ArgumentParser(description="Calculate refund chase and dispute dates from a merchant promise.")
    p.add_argument("--promised-date", required=True, help="Date refund was promised by, YYYY-MM-DD")
    p.add_argument("--grace-days", type=int, default=3, help="Working days to allow for bank processing")
    p.add_argument("--today", default=date.today().isoformat(), help="Reference date YYYY-MM-DD")
    a = p.parse_args()
    promised = date.fromisoformat(a.promised_date)
    today = date.fromisoformat(a.today)
    chase = promised + timedelta(days=a.grace_days)
    print(f"Promised by {promised.isoformat()}; chase from {chase.isoformat()} if not landed.")
    if today < chase: print(f"Wait {(chase-today).days} more day(s), then chase citing reference, amount, and promised date.")
    elif today <= chase + timedelta(days=7): print("Chase now; demand the refund transaction reference, not another promise.")
    else: print("Escalate: open a dispute with your card issuer, attaching the chase trail.")
    print("Refund to original payment method unless you chose store credit.")
    return 0
if __name__ == "__main__": sys.exit(main())
