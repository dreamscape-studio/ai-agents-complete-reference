#!/usr/bin/env python3
"""Track revocation of a closed assistant's account access.

CSV columns: provider,scope,revoked_on,verified_on (dates or blank).
Reports grants still open or unverified. Ollie historically connected
Gmail/Outlook and Google/Outlook/Apple calendars; it shut down
2026-11-06, so live grants to it should not remain. Stdlib only.
"""
import argparse, csv

EXAMPLE = [
    {"provider": "Gmail", "scope": "read mail", "revoked_on": "2026-12-26", "verified_on": ""},
    {"provider": "Google Calendar", "scope": "read/write events", "revoked_on": "", "verified_on": ""},
    {"provider": "Outlook", "scope": "read mail", "revoked_on": "2026-12-26", "verified_on": "2027-01-02"},
]

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file", nargs="?", help="register CSV (default: illustrative example)")
    p.add_argument("--fail-if-open", action="store_true", help="exit 1 if any grant is still open (for checks)")
    a = p.parse_args(argv)
    rows = list(csv.DictReader(open(a.csv_file, encoding="utf-8"))) if a.csv_file else EXAMPLE
    open_count = 0
    for r in rows:
        if not r.get("revoked_on"):
            status = "STILL OPEN - revoke at the provider"
            open_count += 1
        elif not r.get("verified_on"):
            status = "revoked, verification check pending (re-check in a week)"
        else:
            status = "revoked and verified"
        print(f"{r.get('provider','?'):18} scope={r.get('scope','?'):20} {status}")
    print(f"\n{open_count} grant(s) still open out of {len(rows)}.")
    return 1 if (open_count and a.fail_if_open) else 0

if __name__ == "__main__":
    raise SystemExit(main())
