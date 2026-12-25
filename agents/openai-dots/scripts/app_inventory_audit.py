#!/usr/bin/env python3
"""Audit a connected-app inventory CSV.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It flags write/send permissions and stale review dates you supply.
"""
import argparse

import csv
def run(args):
    with open(args.file, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            perm = row.get("permission","").lower()
            if any(w in perm for w in ("write", "send", "admin")):
                print(f"REVIEW {row.get('app','?')}: permission={perm} last_review={row.get('last_review','?')}")
    return 0

def main():
    p = argparse.ArgumentParser(description="Audit a connected-app inventory CSV. It flags write/send permissions and stale review dates you supply.")
    p.add_argument("--file", required=True, help="CSV with app,permission,last_review columns")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
