#!/usr/bin/env python3
"""Annualize subscription costs incl. Tomo price anchors. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    total=0; out=[]
    for part in x.split(','):
        n,p=part.split(':'); total+=float(p)*12; out.append(f'{n}: {float(p)*12:.2f}/year')
    out.append(f'total: {total:.2f}/year'); return '\n'.join(out)

def main():
    parser=argparse.ArgumentParser(description="Annualize subscription costs incl. Tomo price anchors. Input: name:monthly price pairs, comma-separated.")
    parser.add_argument("input", help="name:monthly price pairs, comma-separated")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
