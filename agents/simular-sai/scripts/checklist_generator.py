#!/usr/bin/env python3
"""Generate a Markdown checklist from a title and comma-separated items.

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Generate a Markdown checklist from a title and comma-separated items.')
    p.add_argument('--title',required=True); p.add_argument('--items',required=True)
    a = p.parse_args()
    print('# '+a.title)
    for it in a.items.split(','): print('- [ ] '+it.strip())

if __name__ == "__main__":
    main()
