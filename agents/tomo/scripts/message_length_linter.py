#!/usr/bin/env python3
"""Lint a text to Tomo for length and clarity. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    return f'chars={len(x)} words={len(x.split())} lines={x.count(chr(10))+1} verdict={"ok" if len(x)<=480 else "too long for one text"}'

def main():
    parser=argparse.ArgumentParser(description="Lint a text to Tomo for length and clarity. Input: a draft text message.")
    parser.add_argument("input", help="a draft text message")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
