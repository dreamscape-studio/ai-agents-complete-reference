#!/usr/bin/env python3
"""Check a Folk brief fits a line/character budget. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse,sys
def check(text,max_lines,max_chars):return len(text.splitlines())<=max_lines and len(text)<=max_chars
def main():
    p=argparse.ArgumentParser(description='Message length check');p.add_argument('--max-lines',type=int,default=5);p.add_argument('--max-chars',type=int,default=500);p.add_argument('text')
    a=p.parse_args();ok=check(a.text,a.max_lines,a.max_chars);print('ok' if ok else 'too long');sys.exit(0 if ok else 1)
if __name__=='__main__':main()
