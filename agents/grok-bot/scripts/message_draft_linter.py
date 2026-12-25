"""Lint a draft message for placeholders and risky promises before a Bot sends it."""
import argparse, re, sys
RISKY=["guarantee","guaranteed","refund","free of charge","no charge","by tomorrow","promise","discount","compensation"]
def main():
    p=argparse.ArgumentParser(description="Flag placeholders and promise words in a draft message file.")
    p.add_argument("draft_file")
    a=p.parse_args(); text=open(a.draft_file,encoding="utf-8").read(); issues=0
    for m in re.findall(r"\[[^\]]+\]|\{[^}]+\}|TODO|XXX",text):
        print(f"PLACEHOLDER: {m}"); issues+=1
    low=text.lower()
    for word in RISKY:
        if word in low: print(f"PROMISE WORD: {word!r} - confirm policy allows this"); issues+=1
    print(f"{issues} issue(s). Approve the exact final text before sending." if issues else "No placeholders or promise words found. Still read it in full.")
    return 1 if issues else 0
if __name__=="__main__": sys.exit(main())
