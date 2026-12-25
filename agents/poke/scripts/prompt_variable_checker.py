#!/usr/bin/env python3
"""Find unfilled [bracketed] variables in a prompt before you send it."""
import argparse, re, sys

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", nargs="?", help="prompt file (default stdin)")
    a = p.parse_args()
    text = open(a.file, encoding="utf-8").read() if a.file else sys.stdin.read()
    found = re.findall(r"\[[^\]]+\]", text)
    if found:
        print("UNFILLED: " + ", ".join(found)); raise SystemExit(1)
    print("OK: no unfilled variables")

if __name__ == "__main__": main()
