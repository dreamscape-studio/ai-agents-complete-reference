#!/usr/bin/env python3
"""Check a draft text to Doti for length and readability before sending."""
import argparse, sys
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("text", nargs="?", help="reads stdin if omitted")
    p.add_argument("--max-chars", type=int, default=600)
    a = p.parse_args()
    text = a.text if a.text else sys.stdin.read().strip()
    words = len(text.split())
    print(f"characters: {len(text)}  words: {words}  lines: {text.count(chr(10))+1}")
    if len(text) > a.max_chars:
        print(f"Over {a.max_chars} chars: split into numbered texts or trim context Doti already remembers.")
    if "?" in text and words > 80:
        print("Long text with questions: number the questions so answers map cleanly.")
if __name__ == "__main__":
    main()
