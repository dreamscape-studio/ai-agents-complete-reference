#!/usr/bin/env python3
"""Preview a file rename plan (dry run only; renames nothing).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Preview a file rename plan (dry run only; renames nothing).')
    p.add_argument('folder'); p.add_argument('--prefix',required=True)
    a = p.parse_args()
    import os
    for i,f in enumerate(sorted(os.listdir(a.folder)),1):
        ext=os.path.splitext(f)[1]; print(f'{f} -> {a.prefix}-{i:03d}{ext}')
    print('Dry run only: no files renamed. Approve the preview before any Sai filing task executes.')

if __name__ == "__main__":
    main()
