#!/usr/bin/env python3
"""Redact emails, phone-like numbers and long digit runs from text before sharing. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,re,sys
def main():
    p=argparse.ArgumentParser(description="Redact emails, phone-like numbers and 12+ digit runs from stdin.")
    p.parse_args(); text=sys.stdin.read()
    text=re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+","[email]",text)
    text=re.sub(r"\+?\d[\d -]{7,}\d","[number]",text)
    text=re.sub(r"\d{12,}","[digits]",text)
    print(text,end=""); return 0
if __name__=="__main__": raise SystemExit(main())
