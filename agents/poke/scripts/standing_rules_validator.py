#!/usr/bin/env python3
"""Check a standing-rules text file covers the required sections."""
import argparse, sys

REQUIRED = ["may act alone", "must ask", "never", "ceiling", "quiet hours", "escalate"]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", nargs="?", help="rules text file (default stdin)")
    a = p.parse_args()
    text = (open(a.file, encoding="utf-8").read() if a.file else sys.stdin.read()).lower()
    missing = [r for r in REQUIRED if r not in text]
    if missing:
        print("MISSING: " + ", ".join(missing)); raise SystemExit(1)
    print("OK: all required sections present")

if __name__ == "__main__": main()
