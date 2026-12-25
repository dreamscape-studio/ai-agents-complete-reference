#!/usr/bin/env python3
"""Deduplicate briefing lines so a proactive brief stops repeating itself.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,re
def norm(s): return re.sub(r"[^a-z0-9 ]","",s.lower()).strip()
def main():
    p=argparse.ArgumentParser(description="Print unique briefing lines, preserving order, and count duplicates removed.")
    p.add_argument("file"); args=p.parse_args(); seen=set(); kept=0; dropped=0
    for line in open(args.file,encoding="utf-8"):
        line=line.rstrip()
        if not line.strip(): continue
        if norm(line) in seen: dropped+=1; continue
        seen.add(norm(line)); print(line); kept+=1
    print(f"# kept={kept} duplicates_removed={dropped}")
if __name__=="__main__": main()
