#!/usr/bin/env python3
"""Lint prompt files for unfilled bracket placeholders.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,re,sys
def main():
    p=argparse.ArgumentParser(description="Report unfilled [placeholder] fields in prompt/template files.")
    p.add_argument("files",nargs="+"); args=p.parse_args(); total=0
    for fn in args.files:
        hits=re.findall(r"\[[^\]\n]{2,60}\]",open(fn,encoding="utf-8").read())
        hits=[h for h in hits if not h.startswith("[Comma") and "README" not in h and ".md" not in h]
        if hits: print(f"{fn}: {len(hits)} placeholders e.g. {hits[:3]}"); total+=len(hits)
    print(f"total_placeholders={total} (expected in templates; not in a prompt you are about to send)")
if __name__=="__main__": main()
