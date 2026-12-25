#!/usr/bin/env python3
"""Scan a draft for patterns that need approval before sharing.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It flags email addresses, phone-like numbers, and money amounts in a draft.
"""
import argparse

import re
def run(args):
    text = open(args.file, encoding="utf-8").read()
    for label, pat in [("email", r"[\w.]+@[\w.]+"), ("money", r"\$[\d,]+"),
                       ("phone-like", r"\b\d{3}[- ]\d{3,4}[- ]\d{4}\b")]:
        hits = re.findall(pat, text)
        print(f"{label}: {len(hits)} found")
    return 0

def main():
    p = argparse.ArgumentParser(description="Scan a draft for patterns that need approval before sharing. It flags email addresses, phone-like numbers, and money amounts in a draft.")
    p.add_argument("--file", required=True, help="draft text file to scan locally")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()
