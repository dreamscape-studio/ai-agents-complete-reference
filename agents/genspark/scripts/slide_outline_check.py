#!/usr/bin/env python3
"""Check a Markdown slide outline for overcrowded slides."""
import argparse,sys

def main():
    p=argparse.ArgumentParser(description="Count bullets and words per slide section in a Markdown outline.")
    p.add_argument("file"); p.add_argument("--max-bullets",type=int,default=5); p.add_argument("--max-words",type=int,default=60)
    a=p.parse_args(); slides=[]; cur=None
    for line in open(a.file,encoding="utf-8"):
        if line.startswith("## "): cur=[line[3:].strip(),0,0]; slides.append(cur)
        elif cur is not None:
            cur[2]+=len(line.split())
            if line.lstrip().startswith(("- ","* ")): cur[1]+=1
    for name,bullets,words in slides:
        flag=" OVERCROWDED" if bullets>a.max_bullets or words>a.max_words else ""
        print(f"{name}: bullets={bullets} words={words}{flag}")
    print(f"slides={len(slides)}")
if __name__=="__main__": main()
