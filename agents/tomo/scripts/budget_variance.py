#!/usr/bin/env python3
"""Compare planned vs actual spending categories. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    out=[]
    for part in x.split(','):
        c,p,a=part.split(':'); out.append(f'{c}: variance={float(a)-float(p):+.2f}')
    return '\n'.join(out)

def main():
    parser=argparse.ArgumentParser(description="Compare planned vs actual spending categories. Input: category:planned:actual pairs, comma-separated.")
    parser.add_argument("input", help="category:planned:actual pairs, comma-separated")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
