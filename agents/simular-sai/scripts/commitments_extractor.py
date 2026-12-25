#!/usr/bin/env python3
"""Extract likely commitment lines (owner/date words) from a text file.

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Extract likely commitment lines (owner/date words) from a text file.')
    p.add_argument('text_file')
    a = p.parse_args()
    import re
    lines=open(a.text_file,encoding='utf-8').read().splitlines()
    pat=re.compile(r'\b(will|by|due|deadline|owner|action)\b',re.I)
    hits=[l.strip() for l in lines if pat.search(l)]
    print('\n'.join(hits) if hits else 'No commitment-like lines found; mark owners/deadlines MISSING rather than inventing them.')

if __name__ == "__main__":
    main()
