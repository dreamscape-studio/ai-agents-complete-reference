#!/usr/bin/env python3
# remove_diacritics.py
# Source: lucasayres/python-tools (tools/remove_diacritics.py)
# Author: Lucas Ayres
# Licence: MIT
# Source URL: https://github.com/lucasayres/python-tools/blob/HEAD/tools/remove_diacritics.py
# Usage: python3 remove_diacritics.py 'cafe\u0301 text'  (or pipe text on stdin)
# Adaptation: CLI/stdin wrapper around the source function.
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse, sys, unicodedata
def remove_diacritics(text):
    text = unicodedata.normalize("NFD", text)
    shaved = "".join(c for c in text if not unicodedata.combining(c))
    return unicodedata.normalize("NFC", shaved)
def main():
    p = argparse.ArgumentParser(description="Strip diacritic marks from text.")
    p.add_argument("text", nargs="*"); a = p.parse_args()
    text = " ".join(a.text) if a.text else sys.stdin.read()
    sys.stdout.write(remove_diacritics(text))
    if a.text:
        sys.stdout.write("\n")
if __name__ == "__main__":
    main()
