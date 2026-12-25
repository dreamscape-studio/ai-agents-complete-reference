#!/usr/bin/env python3
"""Validate a message pack file has required sections. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    text=open(x,encoding='utf-8').read().lower()
    need=['setup','proof','miss','review']
    return '\n'.join(f'{n}={n in text}' for n in need)

def main():
    parser=argparse.ArgumentParser(description="Validate a message pack file has required sections. Input: path to a markdown message pack.")
    parser.add_argument("input", help="path to a markdown message pack")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
