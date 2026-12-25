#!/usr/bin/env python3
"""Build a delegation prompt from parts.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It assembles outcome, sources, approval line, and evidence into one prompt.
"""
import argparse

def run(args):
    print(f"Outcome: {args.outcome}")
    print(f"Use only these sources: {args.sources}.")
    print("Draft freely, but ask me before sending, spending, deleting, or sharing.")
    print(f"Return evidence: {args.evidence}. Stay quiet when nothing material changes.")
    return 0

def main():
    p = argparse.ArgumentParser(description="Build a delegation prompt from parts. It assembles outcome, sources, approval line, and evidence into one prompt.")
    p.add_argument("--outcome", required=True, help="desired outcome")
    p.add_argument("--sources", required=True, help="allowed sources")
    p.add_argument("--evidence", required=True, help="evidence to return")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
