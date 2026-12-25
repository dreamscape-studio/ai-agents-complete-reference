#!/usr/bin/env python3
# Connected accounts register printer - Print a markdown register of connected accounts with revocation steps.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Print a connected-accounts register for Instinct access you have granted.")
    p.add_argument("--entry", action="append", required=True, metavar="SERVICE:SCOPE:REVOKE_STEPS",
                   help="Repeat per connection, e.g. --entry 'calendar:read-only:Settings > Apps > Revoke'")
    a = p.parse_args()
    print("| Service | Scope granted | How to revoke |")
    print("|---|---|---|")
    for raw in a.entry:
        service, scope, revoke = raw.split(":", 2)
        print(f"| {service} | {scope} | {revoke} |")
    print("\nReview monthly. Revoke what you no longer use; drill one revocation quarterly.")
    print("Never record passwords or full card numbers in the register.")
    return 0
if __name__ == "__main__": sys.exit(main())
