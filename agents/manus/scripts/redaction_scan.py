#!/usr/bin/env python3
# Scan text for identifier-like patterns; report counts and masked samples only.
import argparse,re
DEMO="Contact alex@example.com or account 123456789012 about invoice 4471."
def mask(s): return s[:2]+"***"+s[-2:] if len(s)>4 else "***"
def main():
    p=argparse.ArgumentParser(description="Count identifier-like patterns before data enters a cloud sandbox.")
    p.add_argument("file",nargs="?",help="text file to scan (demo text if omitted)")
    a=p.parse_args()
    text=open(a.file,encoding="utf-8").read() if a.file else DEMO
    emails=re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+",text)
    longnums=re.findall(r"\b\d{9,}\b",text)
    print(f"email-like: {len(emails)}",[mask(e) for e in emails[:5]])
    print(f"long-number-like (9+ digits): {len(longnums)}",[mask(n) for n in longnums[:5]])
    print("Redact or aggregate identifiers, then re-scan before delegating.")
if __name__=="__main__": main()
