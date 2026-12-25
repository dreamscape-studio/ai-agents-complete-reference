#!/usr/bin/env python3
"""Huffman code construction: codewords and average bits per symbol

Usage: python3 huffman_code_lengths.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    import heapq
    freq=Counter(a.text); heap=[[n,[ch,""]] for ch,n in freq.items()]; heapq.heapify(heap)
    while len(heap)>1:
        lo=heapq.heappop(heap); hi=heapq.heappop(heap)
        for pair in lo[1:]: pair[1]="0"+pair[1]
        for pair in hi[1:]: pair[1]="1"+pair[1]
        heapq.heappush(heap,[lo[0]+hi[0]]+lo[1:]+hi[1:])
    codes={ch:code for ch,code in sorted(heap[0][1:],key=lambda p:(len(p[1]),p[0]))}
    avg=sum(freq[ch]*len(code) for ch,code in codes.items())/len(a.text)
    rows=[f"{ch!r}: freq={freq[ch]} code={code}" for ch,code in codes.items()]
    return "\n".join(rows)+f"\naverage bits/symbol: {avg:.4f} (fixed 8-bit baseline)" 


def main():
    p = argparse.ArgumentParser(description='Huffman code construction: codewords and average bits per symbol')
    p.add_argument("--text", type=str, default='offline offline text coding', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
