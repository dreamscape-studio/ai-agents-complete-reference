#!/usr/bin/env python3
"""TF-IDF term scores across two short documents

Usage: python3 tfidf_two_documents.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    docs=[re.findall(r"[a-z]+",d.lower()) for d in (a.doc1,a.doc2)]
    terms=sorted(set(docs[0])|set(docs[1])); rows=[]
    for t in terms:
        df=sum(t in d for d in docs); idf=math.log((1+len(docs))/(1+df))+1
        rows.append(f"{t}: idf={idf:.4f} tfidf1={docs[0].count(t)/len(docs[0])*idf:.4f} tfidf2={docs[1].count(t)/len(docs[1])*idf:.4f}")
    return "\n".join(rows)


def main():
    p = argparse.ArgumentParser(description='TF-IDF term scores across two short documents')
    p.add_argument("--doc1", type=str, default='cat dog cat bird', help='Document 1')
    p.add_argument("--doc2", type=str, default='dog fish dog', help='Document 2')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
