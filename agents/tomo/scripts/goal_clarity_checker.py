#!/usr/bin/env python3
"""Check a goal statement for measurable parts. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    checks={'has_number':any(ch.isdigit() for ch in x),'has_deadline_word':any(w in x.lower() for w in ['by ','before','daily','weekly','per ']),'length_ok':20<=len(x)<=160}
    return '\n'.join(f'{k}={v}' for k,v in checks.items())

def main():
    parser=argparse.ArgumentParser(description="Check a goal statement for measurable parts. Input: a goal statement.")
    parser.add_argument("input", help="a goal statement")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
