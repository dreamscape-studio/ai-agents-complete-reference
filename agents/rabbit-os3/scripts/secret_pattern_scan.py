#!/usr/bin/env python3
"""Report likely secret locations by line and type only; never prints values.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, re, sys
PATTERNS=[("api-key-like",re.compile(r"(sk-|api[_-]?key\s*[:=])",re.I)),("password-assignment",re.compile(r"password\s*[:=]",re.I)),("card-like",re.compile(r"\b(?:\d[ -]?){13,16}\b")),("private-key",re.compile(r"BEGIN (RSA |EC )?PRIVATE KEY"))]
def main():
    p=argparse.ArgumentParser(description="Scan for likely secrets (locations only)"); p.add_argument("file"); a=p.parse_args()
    hits=0
    for n,line in enumerate(open(a.file,encoding="utf-8",errors="replace"),1):
        for name,pat in PATTERNS:
            if pat.search(line): hits+=1; print(f"line {n}: {name} (value withheld)")
    print(f"{hits} possible secret location(s); rotate anything real that reached chat")
    return 1 if hits else 0
if __name__=="__main__": sys.exit(main())
