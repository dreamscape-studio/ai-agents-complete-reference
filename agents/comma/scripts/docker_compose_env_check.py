#!/usr/bin/env python3
"""Check a self-host compose/env setup by key names only, never printing secret values.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,re,os
WANT=["DATABASE_URL","BACKUP","TLS","DOMAIN","UPDATE"]
def main():
    p=argparse.ArgumentParser(description="Report which expected key names appear in compose/env files. Values are never printed.")
    p.add_argument("files",nargs="+"); args=p.parse_args(); text=""
    for fn in args.files: text+=open(fn,encoding="utf-8",errors="ignore").read().upper()
    for k in WANT: print(f"{'OK ' if k in text else 'MISS'} {k}")
    print("note: presence of a key name is not proof backups restore; run a restore drill.")
if __name__=="__main__": main()
