#!/usr/bin/env python3
"""Validate a Folk skill specification contains trigger/cadence/stop. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse,sys
REQ=['trigger','cadence','approval','stop']
def check(text):return [r for r in REQ if r not in text.lower()]
def main():
    p=argparse.ArgumentParser(description='Skill spec validator');p.add_argument('file')
    a=p.parse_args();missing=check(open(a.file,encoding='utf-8').read());print('missing',missing);sys.exit(1 if missing else 0)
if __name__=='__main__':main()
