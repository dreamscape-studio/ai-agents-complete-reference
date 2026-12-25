#!/usr/bin/env python3
"""Inventory a folder of Sai artifacts (read-only listing with sizes).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Inventory a folder of Sai artifacts (read-only listing with sizes).')
    p.add_argument('folder')
    a = p.parse_args()
    import os
    total=0
    for root,dirs,files in os.walk(a.folder):
        for f in sorted(files):
            p=os.path.join(root,f); s=os.path.getsize(p); total+=s; print(f'{s:>10,}  {p}')
    print(f'Total bytes: {total:,}')

if __name__ == "__main__":
    main()
