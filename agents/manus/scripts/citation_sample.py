#!/usr/bin/env python3
# Sample citation lines reproducibly for a citation audit.
import argparse,random
DEMO=[f"Claim {i} - source {i} (2026)" for i in range(1,41)]
def main():
    p=argparse.ArgumentParser(description="Draw a seeded random sample of citation lines to verify by hand.")
    p.add_argument("file",nargs="?",help="text file, one citation per line (demo list if omitted)")
    p.add_argument("--n",type=int,default=8)
    p.add_argument("--seed",type=int,default=42,help="fixed seed makes the sample reproducible")
    a=p.parse_args()
    lines=[l.strip() for l in open(a.file,encoding="utf-8")] if a.file else DEMO
    lines=[l for l in lines if l]
    sample=random.Random(a.seed).sample(lines,min(a.n,len(lines)))
    for i,s in enumerate(sample,1): print(f"{i}. {s}  [ ] confirmed  [ ] failed")
    print(f"Sampled {len(sample)} of {len(lines)} citations (seed {a.seed}).")
if __name__=="__main__": main()
