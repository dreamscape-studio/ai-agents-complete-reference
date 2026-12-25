#!/usr/bin/env python3
"""Validate a per-channel consent register CSV. Local only, no network.
Expected columns: channel,default,exceptions,hours,revoke,reviewed
default must be allow, ask or never."""
import argparse, csv, sys
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file",help="consent register CSV")
    a=p.parse_args(); problems=[]; seen=set()
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for n,row in enumerate(csv.DictReader(f),2):
            ch=(row.get("channel") or "").strip().lower()
            d=(row.get("default") or "").strip().lower()
            if not ch: problems.append(f"line {n}: missing channel")
            if ch in seen: problems.append(f"line {n}: duplicate channel {ch}")
            seen.add(ch)
            if d not in {"allow","ask","never"}:
                problems.append(f"line {n}: default must be allow/ask/never, got {d!r}")
            if not (row.get("revoke") or "").strip():
                problems.append(f"line {n}: missing revocation steps for {ch}")
            if not (row.get("hours") or "").strip():
                problems.append(f"line {n}: missing allowed hours/timezone for {ch}")
    for ch in ("email","call","text"):
        if ch not in seen: problems.append(f"missing channel row: {ch}")
    print("\n".join(problems) if problems else "OK: consent register complete")
    return 1 if problems else 0
if __name__=="__main__": sys.exit(main())
