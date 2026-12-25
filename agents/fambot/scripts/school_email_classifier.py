#!/usr/bin/env python3
"""School Email Classifier — Fambot family-logistics utility.

Classify school email text into slip, RSVP, closure, theme, sign-up, or form
Original work for AI Agents - Complete - Reference, MIT licence.
Safety: standard library only, local files or arguments only, read-only,
stdout only, no network, no secrets, deletes nothing.
Usage: python3 school_email_classifier.py --help
"""
import argparse, sys
RULES=[("closure",["closure","closed","delay","early dismissal","snow"]),
("permission-slip",["permission slip","consent","sign and return","field trip"]),
("rsvp",["rsvp","reply by","invited","party"]),
("sign-up",["sign up","sign-up","volunteer slot","register","deadline"]),
("theme-day",["theme day","dress up","costume","wear"]),
("form",["form","paperwork","submit","attachment","medical"]),
("bring-item",["bring","pack","lunch","kit","library book"])]
def main():
    p=argparse.ArgumentParser(description="Classify school email text by keyword rules; prints matched categories with evidence words.")
    p.add_argument("file",help="text file or - for stdin"); a=p.parse_args()
    text=(sys.stdin.read() if a.file=="-" else open(a.file,encoding="utf-8").read()).lower()
    matched=False
    for name,phrases in RULES:
        evidence=sorted({ph for ph in phrases if ph in text})
        if evidence: matched=True; print(f"{name}: {', '.join(evidence)}")
    if not matched: print("unclassified: no school-action keywords found; read manually")
if __name__=="__main__": main()
