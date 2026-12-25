#!/usr/bin/env python3
"""Connection Register Validator — Fambot family-logistics utility.

Check a connection register CSV for missing scope or revocation details
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 connection_register_validator.py --help
"""
import argparse, csv
REQUIRED=["account","connected_on","scope","revoke_how","last_checked"]
def main():
    p=argparse.ArgumentParser(description="Validate a connection register CSV for missing scope or revocation details.")
    p.add_argument("file"); a=p.parse_args()
    rows=list(csv.DictReader(open(a.file,encoding="utf-8")))
    problems=0
    for i,r in enumerate(rows,start=2):
        missing=[f for f in REQUIRED if not (r.get(f,"") or "").strip()]
        if missing:
            problems+=1; print(f"line {i} ({r.get('account','?')}): missing {', '.join(missing)}")
    print(f"# {problems} incomplete row(s) of {len(rows)}; a register without revocation steps is not an exit plan")
if __name__=="__main__": main()
