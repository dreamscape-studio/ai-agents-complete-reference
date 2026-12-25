#!/usr/bin/env python3
"""Track deeper-work allowance use from daily counts.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It totals and average of daily counts you enter; limits are not published.
"""
import argparse

def run(args):
    counts = [int(x) for x in args.counts.split(",") if x.strip()]
    print(f"days: {len(counts)} total: {sum(counts)} "
          f"average: {sum(counts)/len(counts):.1f} max: {max(counts)}")
    print("note: exact dot allowances are NOT VERIFIED; verify in your account")
    return 0

def main():
    p = argparse.ArgumentParser(description="Track deeper-work allowance use from daily counts. It totals and average of daily counts you enter; limits are not published.")
    p.add_argument("--counts", required=True, help="comma-separated daily counts")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
