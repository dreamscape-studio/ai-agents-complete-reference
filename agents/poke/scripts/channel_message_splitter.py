#!/usr/bin/env python3
"""Split a long message into numbered chunks that fit a character limit."""
import argparse, sys, textwrap

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--limit", type=int, default=500, help="max chars per chunk")
    p.add_argument("text", nargs="*", help="message (default stdin)")
    a = p.parse_args()
    text = " ".join(a.text) if a.text else sys.stdin.read().strip()
    chunks = textwrap.wrap(text, width=max(20, a.limit - 8)) or [""]
    for i, chunk in enumerate(chunks, 1):
        print(f"[{i}/{len(chunks)}] {chunk}")

if __name__ == "__main__": main()
