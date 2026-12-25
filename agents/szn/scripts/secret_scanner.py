#!/usr/bin/env python3
"""Scan a text file for secret-like patterns. Reports line and type only,
never the matched value. Use before pasting anything into a thread."""
import argparse, re, sys
PATTERNS={"password assignment":r"(?i)password\s*[:=]\s*\S+",
"api key assignment":r"(?i)(api[_-]?key|secret|token)\s*[:=]\s*\S+",
"card-like number":r"\b(?:\d[ -]?){13,19}\b",
"one-time code phrase":r"(?i)(otp|one[- ]time code|verification code)\D{0,20}\d{4,8}",
"private key header":r"BEGIN [A-Z ]*PRIVATE KEY"}
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("text_file")
    a=p.parse_args(); hits=0
    with open(a.text_file,encoding="utf-8",errors="replace") as f:
        for n,line in enumerate(f,1):
            for name,pat in PATTERNS.items():
                if re.search(pat,line): print(f"line {n}: {name}"); hits+=1
    print(f"total findings: {hits}")
    return 1 if hits else 0
if __name__=="__main__": sys.exit(main())
