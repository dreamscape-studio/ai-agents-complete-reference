#!/usr/bin/env python3
"""Extract and deduplicate URLs from a text file, e.g. a saved Doti report."""
import argparse, re
from collections import Counter
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a = p.parse_args()
    text = open(a.file, encoding="utf-8").read()
    urls = re.findall(r"https?://[^\s)\]]+", text)
    for url, count in Counter(urls).most_common():
        print(f"{count}x  {url}")
    print(f"{len(set(urls))} unique links. Open load-bearing sources yourself.")
if __name__ == "__main__":
    main()
