#!/usr/bin/env python3
# decimal_to_roman.py
# Source: lucasayres/python-tools (tools/decimal_to_roman.py)
# Author: Lucas Ayres
# Licence: MIT
# Source URL: https://github.com/lucasayres/python-tools/blob/HEAD/tools/decimal_to_roman.py
# Usage: python3 decimal_to_roman.py 2026
# Adaptation: CLI wrapper with range validation (1..3999).
# Safety: local files/arguments only; prints to stdout, writes nothing,
# deletes nothing, uses no network, asks for no secrets. Standard library only.

import argparse, sys
TABLE = [("M",1000),("CM",900),("D",500),("CD",400),("C",100),("XC",90),
         ("L",50),("XL",40),("X",10),("IX",9),("V",5),("IV",4),("I",1)]
def decimal_to_roman(dec):
    out = []
    for numeral, value in TABLE:
        while dec >= value:
            out.append(numeral); dec -= value
    return "".join(out)
def main():
    p = argparse.ArgumentParser(description="Convert a decimal number (1-3999) to Roman numerals.")
    p.add_argument("value", type=int); a = p.parse_args()
    if not 1 <= a.value <= 3999:
        sys.exit("error: value must be between 1 and 3999")
    print(decimal_to_roman(a.value))
if __name__ == "__main__":
    main()
