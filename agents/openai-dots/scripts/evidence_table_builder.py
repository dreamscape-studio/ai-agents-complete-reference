#!/usr/bin/env python3
"""Build an evidence table skeleton.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It markdown table with claim, source, date, confidence columns for N claims.
"""
import argparse

def run(args):
    print("| Claim | Source | Date | Confidence |")
    print("|---|---|---|---|")
    for i in range(1, args.claims + 1):
        print(f"| claim {i} |  |  |  |")
    return 0

def main():
    p = argparse.ArgumentParser(description="Build an evidence table skeleton. It markdown table with claim, source, date, confidence columns for N claims.")
    p.add_argument("--claims", type=int, required=True, help="number of claim rows")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
