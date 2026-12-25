#!/usr/bin/env python3
"""Calculate a bill increase percentage.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It old versus new amount with threshold flag.
"""
import argparse

def run(args):
    pct = (args.new - args.old) / args.old * 100 if args.old else 0
    print(f"change: {args.new-args.old:+.2f} ({pct:+.1f}%) "
          f"over {args.threshold}% threshold: {abs(pct) >= args.threshold}")
    return 0

def main():
    p = argparse.ArgumentParser(description="Calculate a bill increase percentage. It old versus new amount with threshold flag.")
    p.add_argument("--old", type=float, required=True, help="previous amount")
    p.add_argument("--new", type=float, required=True, help="new amount")
    p.add_argument("--threshold", type=float, required=True, help="alert threshold percent")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
