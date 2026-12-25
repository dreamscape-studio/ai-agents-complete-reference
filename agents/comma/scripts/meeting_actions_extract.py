#!/usr/bin/env python3
"""Extract owner/action/date lines from meeting notes.

Original utility for the Comma reference (MIT). Safe, standard library only,
no network access, no writes unless explicitly stated. Comma credits are
documented as 1,000 = $1 with no rollover (snapshot 2026-12-25).
"""

import argparse,re
PAT=re.compile(r"^\s*(?:[-*]\s*)?(?P<owner>[A-Z][\w .'-]{0,40}?)\s*:\s*(?P<action>.+?)(?:\s+by\s+(?P<date>\d{4}-\d{2}-\d{2}))?\s*$")
def main():
    p=argparse.ArgumentParser(description="Extract 'Owner: action by YYYY-MM-DD' lines; flag actions with no date.")
    p.add_argument("notes_file"); args=p.parse_args(); found=0
    for line in open(args.notes_file,encoding="utf-8"):
        m=PAT.match(line.rstrip())
        if m and len(m.group("action"))>3:
            found+=1; print(f"{m.group('owner')} | {m.group('action')} | {m.group('date') or 'NO DATE - assign one'}")
    print(f"actions={found}")
if __name__=="__main__": main()
