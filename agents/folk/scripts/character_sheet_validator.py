#!/usr/bin/env python3
"""Validate required fields in a character sheet text file. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse,sys
REQ=['Name:','One-line','Voice:','Boundaries:']
def check(text):return [r for r in REQ if r not in text]
def main():
    p=argparse.ArgumentParser(description='Character sheet validator');p.add_argument('file')
    a=p.parse_args();missing=check(open(a.file,encoding='utf-8').read());print('missing',missing);sys.exit(1 if missing else 0)
if __name__=='__main__':main()
